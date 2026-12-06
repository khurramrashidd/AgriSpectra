"""Model building, training and evaluation for AgriSpectra (no Streamlit imports)."""
from __future__ import annotations

import io
import pickle
import time
from dataclasses import dataclass, field
from typing import Callable, Optional

import numpy as np
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    cohen_kappa_score,
    confusion_matrix,
    f1_score,
    precision_recall_fscore_support,
)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from .datasets import Scene

MODEL_NAMES = {
    "knn": "k-Nearest Neighbours (kNN)",
    "gnb": "Gaussian Naive Bayes",
    "svm": "Support Vector Machine (RBF)",
    "rf": "Random Forest",
    "mlp": "Neural Network (MLP)",
}
MODEL_SHORT = {"knn": "kNN", "gnb": "NaiveBayes", "svm": "SVM", "rf": "RandomForest", "mlp": "MLP"}

DEFAULT_PARAMS = {
    "knn": {"n_neighbors": 5, "weights": "distance"},
    "gnb": {},
    "svm": {"C": 100.0, "gamma": "scale"},
    "rf": {"n_estimators": 200, "max_depth": None},
    "mlp": {"hidden": 128, "max_iter": 300},
}


@dataclass
class PrepConfig:
    train_frac: float = 0.2
    max_train: int = 5000
    standardize: bool = True
    pca_components: int = 0  # 0 = off
    seed: int = 42


@dataclass
class SplitData:
    X_train: np.ndarray
    X_test: np.ndarray
    y_train: np.ndarray
    y_test: np.ndarray
    idx_test: np.ndarray  # flat pixel indices of the test set
    stratified: bool


@dataclass
class RunResult:
    scene_id: str
    model_key: str
    params: dict
    prep: PrepConfig
    labels: list[int]
    class_names: dict[int, str]
    y_test: np.ndarray
    y_pred: np.ndarray
    idx_test: np.ndarray
    oa: float
    aa: float
    kappa: float
    f1_macro: float
    per_class: list[dict]
    cm: np.ndarray
    train_seconds: float
    predict_seconds: float
    n_train: int
    n_test: int
    explained_variance: Optional[float]
    pipeline: Pipeline
    pred_map: Optional[np.ndarray] = None
    map_scope: str = "labeled"
    stratified: bool = True
    created: float = field(default_factory=time.time)

    @property
    def model_name(self) -> str:
        return MODEL_NAMES[self.model_key]

    def summary_row(self) -> dict:
        return {
            "Model": self.model_name,
            "OA (%)": round(self.oa * 100, 2),
            "AA (%)": round(self.aa * 100, 2),
            "Kappa": round(self.kappa, 4),
            "Macro F1": round(self.f1_macro, 4),
            "Train (s)": round(self.train_seconds, 2),
            "Predict (s)": round(self.predict_seconds, 2),
            "Train px": self.n_train,
            "Test px": self.n_test,
        }

    def model_bytes(self) -> bytes:
        buf = io.BytesIO()
        pickle.dump(
            {"pipeline": self.pipeline, "class_names": self.class_names,
             "model": self.model_name, "params": self.params,
             "note": "Load with pickle using the same scikit-learn version. "
                     "Input: array of shape (n_pixels, n_bands)."},
            buf,
        )
        return buf.getvalue()


def build_classifier(key: str, params: dict, seed: int = 42):
    p = {**DEFAULT_PARAMS[key], **(params or {})}
    if key == "knn":
        return KNeighborsClassifier(n_neighbors=int(p["n_neighbors"]), weights=p["weights"], n_jobs=-1)
    if key == "gnb":
        return GaussianNB()
    if key == "svm":
        return SVC(C=float(p["C"]), gamma=p["gamma"], kernel="rbf", random_state=seed)
    if key == "rf":
        depth = p.get("max_depth")
        return RandomForestClassifier(
            n_estimators=int(p["n_estimators"]), max_depth=int(depth) if depth else None,
            n_jobs=-1, random_state=seed,
        )
    if key == "mlp":
        return MLPClassifier(
            hidden_layer_sizes=(int(p["hidden"]), int(p["hidden"]) // 2),
            max_iter=int(p["max_iter"]), early_stopping=True, random_state=seed,
        )
    raise ValueError(f"Unknown model '{key}'")


def build_pipeline(key: str, params: dict, prep: PrepConfig, n_features: int) -> Pipeline:
    steps = []
    if prep.standardize:
        steps.append(("scaler", StandardScaler()))
    if prep.pca_components and prep.pca_components > 0:
        n = int(min(prep.pca_components, n_features))
        steps.append(("pca", PCA(n_components=n, random_state=prep.seed)))
    steps.append(("clf", build_classifier(key, params, prep.seed)))
    return Pipeline(steps)


def make_split(scene: Scene, prep: PrepConfig) -> SplitData:
    """Stratified split of labelled pixels; PCA/scaling are fitted later on train only."""
    X, y, idx = scene.labeled_pixels()
    frac = float(np.clip(prep.train_frac, 0.01, 0.95))
    _, counts = np.unique(y, return_counts=True)
    stratify = y if counts.min() >= 2 else None
    try:
        X_tr, X_te, y_tr, y_te, i_tr, i_te = train_test_split(
            X, y, idx, train_size=frac, random_state=prep.seed, stratify=stratify)
    except ValueError:
        stratify = None
        X_tr, X_te, y_tr, y_te, i_tr, i_te = train_test_split(
            X, y, idx, train_size=frac, random_state=prep.seed)

    # Cap the training set so SVM / MLP stay fast on the free hosting tier.
    if prep.max_train and len(y_tr) > prep.max_train:
        _, c = np.unique(y_tr, return_counts=True)
        strat2 = y_tr if c.min() >= 2 else None
        try:
            X_tr, _, y_tr, _ = train_test_split(
                X_tr, y_tr, train_size=int(prep.max_train), random_state=prep.seed, stratify=strat2)
        except ValueError:
            X_tr, _, y_tr, _ = train_test_split(
                X_tr, y_tr, train_size=int(prep.max_train), random_state=prep.seed)

    return SplitData(X_tr, X_te, y_tr, y_te, i_te, stratified=stratify is not None)


def _chunked_predict(pipe: Pipeline, X: np.ndarray, chunk: int = 20000,
                     progress: Optional[Callable[[float], None]] = None) -> np.ndarray:
    out = np.empty(len(X), dtype=np.int32)
    n = len(X)
    for start in range(0, n, chunk):
        stop = min(start + chunk, n)
        out[start:stop] = pipe.predict(X[start:stop])
        if progress:
            progress(stop / max(n, 1))
    return out


def evaluate(y_true: np.ndarray, y_pred: np.ndarray, labels: list[int], names: dict[int, str]):
    cm = confusion_matrix(y_true, y_pred, labels=labels)
    oa = accuracy_score(y_true, y_pred)
    with np.errstate(divide="ignore", invalid="ignore"):
        per_class_acc = np.where(cm.sum(1) > 0, np.diag(cm) / cm.sum(1), np.nan)
    aa = float(np.nanmean(per_class_acc))
    kappa = cohen_kappa_score(y_true, y_pred, labels=labels)
    f1m = f1_score(y_true, y_pred, labels=labels, average="macro", zero_division=0)
    p, r, f, s = precision_recall_fscore_support(y_true, y_pred, labels=labels, zero_division=0)
    per_class = [
        {"Label": lab, "Class": names.get(lab, f"Class {lab}"), "Precision": round(float(p[i]), 4),
         "Recall (accuracy)": round(float(r[i]), 4), "F1": round(float(f[i]), 4),
         "Test px": int(s[i])}
        for i, lab in enumerate(labels)
    ]
    return float(oa), aa, float(kappa), float(f1m), per_class, cm


def predict_map(scene: Scene, pipe: Pipeline, scope: str = "labeled",
                progress: Optional[Callable[[float], None]] = None) -> np.ndarray:
    """Predict a class map. scope='labeled' -> only ground-truth pixels; 'full' -> every pixel."""
    flat = scene.cube.reshape(-1, scene.bands)
    out = np.zeros(scene.height * scene.width, dtype=np.int32)
    if scope == "full":
        out[:] = _chunked_predict(pipe, flat, progress=progress)
    else:
        idx = np.flatnonzero(scene.gt.reshape(-1) > 0)
        out[idx] = _chunked_predict(pipe, flat[idx], progress=progress)
    return out.reshape(scene.height, scene.width)


def run_experiment(scene: Scene, model_key: str, params: dict, prep: PrepConfig,
                   map_scope: Optional[str] = "labeled", split: Optional[SplitData] = None,
                   progress: Optional[Callable[[str, float], None]] = None) -> RunResult:
    """Train one model end to end and return a RunResult."""
    def report(msg: str, frac: float):
        if progress:
            progress(msg, frac)

    report("split", 0.05)
    split = split or make_split(scene, prep)
    pipe = build_pipeline(model_key, params, prep, scene.bands)

    report("train", 0.15)
    t0 = time.perf_counter()
    pipe.fit(split.X_train, split.y_train)
    t_train = time.perf_counter() - t0

    report("predict", 0.55)
    t0 = time.perf_counter()
    y_pred = _chunked_predict(pipe, split.X_test)
    t_pred = time.perf_counter() - t0

    labels = scene.labels
    oa, aa, kappa, f1m, per_class, cm = evaluate(split.y_test, y_pred, labels, scene.class_names)

    ev = None
    if "pca" in pipe.named_steps:
        ev = float(np.sum(pipe.named_steps["pca"].explained_variance_ratio_))

    pred_map = None
    if map_scope:
        report("map", 0.75)
        pred_map = predict_map(scene, pipe, map_scope,
                               progress=lambda f: report("map", 0.75 + 0.24 * f))
    report("done", 1.0)

    return RunResult(
        scene_id=scene.scene_id, model_key=model_key,
        params={**DEFAULT_PARAMS[model_key], **(params or {})}, prep=prep, labels=labels,
        class_names=dict(scene.class_names), y_test=split.y_test, y_pred=y_pred,
        idx_test=split.idx_test, oa=oa, aa=aa, kappa=kappa, f1_macro=f1m, per_class=per_class,
        cm=cm, train_seconds=t_train, predict_seconds=t_pred, n_train=len(split.y_train),
        n_test=len(split.y_test), explained_variance=ev, pipeline=pipe, pred_map=pred_map,
        map_scope=map_scope or "none", stratified=split.stratified,
    )


def error_map(scene: Scene, result: RunResult) -> np.ndarray:
    """0 = not in test set, 1 = correct, 2 = wrong (test pixels only)."""
    out = np.zeros(scene.height * scene.width, dtype=np.int8)
    correct = result.y_pred == result.y_test
    out[result.idx_test[correct]] = 1
    out[result.idx_test[~correct]] = 2
    return out.reshape(scene.height, scene.width)


def ndvi(scene: Scene, red_band: int, nir_band: int) -> np.ndarray:
    red = scene.cube[:, :, red_band].astype(np.float32)
    nir = scene.cube[:, :, nir_band].astype(np.float32)
    denom = nir + red
    with np.errstate(divide="ignore", invalid="ignore"):
        v = np.where(np.abs(denom) > 1e-6, (nir - red) / denom, 0.0)
    return np.clip(v, -1, 1).astype(np.float32)


def default_ndvi_bands(scene: Scene) -> tuple[int, int]:
    r = scene.nearest_band(670)
    n = scene.nearest_band(800)
    if r is None or n is None:
        b = scene.bands
        return int(b * 0.3), int(b * 0.6)
    return r, n


def class_area_table(label_map: np.ndarray, names: dict[int, str], gsd_m: float) -> list[dict]:
    """Area per class in hectares from a label map and pixel size."""
    px_area_ha = (gsd_m * gsd_m) / 10_000.0
    vals, counts = np.unique(label_map[label_map > 0], return_counts=True)
    total = counts.sum() if len(counts) else 1
    rows = []
    for v, c in sorted(zip(vals, counts), key=lambda t: -t[1]):
        rows.append({"Class": names.get(int(v), f"Class {int(v)}"), "Pixels": int(c),
                     "Area (ha)": round(float(c) * px_area_ha, 2),
                     "Share (%)": round(100.0 * c / total, 2)})
    return rows
