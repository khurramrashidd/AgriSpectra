"""Dataset registry and loaders for AgriSpectra.

Pure Python / NumPy (no Streamlit imports) so it can be unit-tested and reused.
"""
from __future__ import annotations

import io
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

import numpy as np
from scipy.io import loadmat

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# Protects the free Streamlit Cloud container (about 1 GB RAM) from huge uploads.
MAX_CUBE_ELEMENTS = 80_000_000


class DatasetError(ValueError):
    """Raised with a user-friendly message when a file cannot be used."""


# --------------------------------------------------------------------------------------
# Approximate band centre wavelengths (nm). Documented as approximate in the UI.
# --------------------------------------------------------------------------------------
def _aviris_wavelengths(n_original: int, removed: list[int]) -> np.ndarray:
    removed_set = set(removed)
    kept = [i for i in range(n_original) if i not in removed_set]
    return 400.0 + np.asarray(kept, dtype=float) * (2500.0 - 400.0) / (n_original - 1)


def _indian_pines_wl() -> np.ndarray:
    # 220 AVIRIS bands, water-absorption bands 104-108, 150-163 and 220 (1-based) removed -> 200
    removed = list(range(103, 108)) + list(range(149, 163)) + [219]
    return _aviris_wavelengths(220, removed)


def _salinas_wl() -> np.ndarray:
    # 224 AVIRIS bands, bands 108-112, 154-167 and 224 (1-based) removed -> 204
    removed = list(range(107, 112)) + list(range(153, 167)) + [223]
    return _aviris_wavelengths(224, removed)


def _pavia_wl() -> np.ndarray:
    # ROSIS, 103 bands between 430 and 860 nm
    return np.linspace(430.0, 860.0, 103)


@dataclass(frozen=True)
class DatasetInfo:
    key: str
    name: str
    image_file: str
    gt_file: str
    sensor: str
    location: str
    year: str
    gsd_m: float
    spectral_range: str
    classes: tuple[str, ...]
    sdgs: tuple[int, ...]
    theme: str  # "agriculture" or "urban"
    credit: str


BUNDLED: dict[str, DatasetInfo] = {
    "indian_pines": DatasetInfo(
        key="indian_pines",
        name="Indian Pines",
        image_file="Indian_pines_corrected.mat",
        gt_file="Indian_pines_gt.mat",
        sensor="AVIRIS (airborne)",
        location="North-western Indiana, USA",
        year="1992",
        gsd_m=20.0,
        spectral_range="400-2500 nm",
        classes=(
            "Alfalfa", "Corn-notill", "Corn-mintill", "Corn", "Grass-pasture", "Grass-trees",
            "Grass-pasture-mowed", "Hay-windrowed", "Oats", "Soybean-notill", "Soybean-mintill",
            "Soybean-clean", "Wheat", "Woods", "Buildings-Grass-Trees-Drives", "Stone-Steel-Towers",
        ),
        sdgs=(2, 15, 13),
        theme="agriculture",
        credit="AVIRIS sensor; ground truth by Purdue University (Baumgardner, Biehl & Landgrebe).",
    ),
    "salinas": DatasetInfo(
        key="salinas",
        name="Salinas Valley",
        image_file="Salinas_corrected.mat",
        gt_file="Salinas_gt.mat",
        sensor="AVIRIS (airborne)",
        location="Salinas Valley, California, USA",
        year="1998",
        gsd_m=3.7,
        spectral_range="400-2500 nm",
        classes=(
            "Broccoli green weeds 1", "Broccoli green weeds 2", "Fallow", "Fallow rough plow",
            "Fallow smooth", "Stubble", "Celery", "Grapes untrained", "Soil vineyard develop",
            "Corn senesced green weeds", "Lettuce romaine 4wk", "Lettuce romaine 5wk",
            "Lettuce romaine 6wk", "Lettuce romaine 7wk", "Vineyard untrained",
            "Vineyard vertical trellis",
        ),
        sdgs=(2, 15, 13),
        theme="agriculture",
        credit="AVIRIS sensor (NASA JPL).",
    ),
    "pavia_u": DatasetInfo(
        key="pavia_u",
        name="Pavia University",
        image_file="PaviaU.mat",
        gt_file="PaviaU_gt.mat",
        sensor="ROSIS (airborne)",
        location="Pavia, northern Italy",
        year="2001",
        gsd_m=1.3,
        spectral_range="430-860 nm",
        classes=(
            "Asphalt", "Meadows", "Gravel", "Trees", "Painted metal sheets", "Bare soil",
            "Bitumen", "Self-blocking bricks", "Shadows",
        ),
        sdgs=(11, 15, 13),
        theme="urban",
        credit="ROSIS sensor; data courtesy of Prof. Paolo Gamba, University of Pavia.",
    ),
}

_WAVELENGTHS = {
    "indian_pines": _indian_pines_wl,
    "salinas": _salinas_wl,
    "pavia_u": _pavia_wl,
}


@dataclass
class Scene:
    """A hyperspectral cube (H, W, B) with its ground-truth label map (H, W)."""

    scene_id: str
    name: str
    cube: np.ndarray
    gt: np.ndarray
    class_names: dict[int, str]
    wavelengths: Optional[np.ndarray] = None
    info: Optional[DatasetInfo] = None
    gsd_m: Optional[float] = None
    meta: dict = field(default_factory=dict)

    @property
    def height(self) -> int:
        return int(self.cube.shape[0])

    @property
    def width(self) -> int:
        return int(self.cube.shape[1])

    @property
    def bands(self) -> int:
        return int(self.cube.shape[2])

    @property
    def labels(self) -> list[int]:
        return sorted(self.class_names.keys())

    @property
    def n_classes(self) -> int:
        return len(self.class_names)

    @property
    def labeled_mask(self) -> np.ndarray:
        return self.gt > 0

    @property
    def n_labeled(self) -> int:
        return int(self.labeled_mask.sum())

    def band_label(self, band: int) -> str:
        if self.wavelengths is not None and 0 <= band < len(self.wavelengths):
            return f"Band {band} (~{self.wavelengths[band]:.0f} nm)"
        return f"Band {band}"

    def nearest_band(self, nm: float) -> Optional[int]:
        if self.wavelengths is None:
            return None
        return int(np.argmin(np.abs(self.wavelengths - nm)))

    def class_counts(self) -> dict[int, int]:
        vals, counts = np.unique(self.gt[self.gt > 0], return_counts=True)
        return {int(v): int(c) for v, c in zip(vals, counts)}

    def labeled_pixels(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Return (X, y, flat_index) for every labelled pixel."""
        flat_gt = self.gt.reshape(-1)
        idx = np.flatnonzero(flat_gt > 0)
        X = self.cube.reshape(-1, self.bands)[idx]
        return X, flat_gt[idx], idx


# --------------------------------------------------------------------------------------
# .mat reading
# --------------------------------------------------------------------------------------
def _read_mat_arrays(source) -> dict[str, np.ndarray]:
    """Read every numeric array from a .mat file (v5 via SciPy, v7.3 via h5py)."""
    if isinstance(source, (bytes, bytearray)):
        source = io.BytesIO(source)
    try:
        raw = loadmat(source)
        return {
            k: v for k, v in raw.items()
            if not k.startswith("_") and isinstance(v, np.ndarray) and v.dtype.kind in "biuf"
        }
    except (NotImplementedError, ValueError) as exc:
        # MATLAB v7.3 files are HDF5 underneath.
        try:
            import h5py  # optional dependency
        except ImportError:  # pragma: no cover
            raise DatasetError(
                "This looks like a MATLAB v7.3 file. Re-save it in MATLAB with "
                "save(..., '-v7') or install h5py."
            ) from exc
        if hasattr(source, "seek"):
            source.seek(0)
        out: dict[str, np.ndarray] = {}
        try:
            with h5py.File(source, "r") as f:
                def visit(name, obj):
                    if isinstance(obj, h5py.Dataset) and obj.dtype.kind in "biuf":
                        # MATLAB stores column-major: reverse the axes.
                        out[name.split("/")[-1]] = np.asarray(obj[()]).transpose()
                f.visititems(visit)
        except OSError as exc2:
            raise DatasetError("The file is not a readable MATLAB .mat file.") from exc2
        return out


def _pick(arrays: dict[str, np.ndarray], ndim: int, what: str) -> np.ndarray:
    candidates = [a for a in arrays.values() if a.ndim == ndim]
    if not candidates:
        found = ", ".join(f"{k}{tuple(v.shape)}" for k, v in arrays.items()) or "nothing numeric"
        raise DatasetError(f"No {ndim}-D array found in the {what} file (found: {found}).")
    return max(candidates, key=lambda a: a.size)


def build_scene(cube: np.ndarray, gt: np.ndarray, *, scene_id: str, name: str,
                class_names: Optional[dict[int, str]] = None,
                wavelengths: Optional[np.ndarray] = None,
                info: Optional[DatasetInfo] = None,
                gsd_m: Optional[float] = None) -> Scene:
    """Validate and normalise a cube + ground truth into a Scene."""
    if cube.ndim != 3:
        raise DatasetError(f"The image must be 3-D (rows x cols x bands); got shape {cube.shape}.")
    if gt.ndim != 2:
        raise DatasetError(f"The ground truth must be 2-D (rows x cols); got shape {gt.shape}.")

    # Accept band-first cubes (B, H, W) too.
    if cube.shape[:2] != gt.shape and cube.shape[1:] == gt.shape:
        cube = np.moveaxis(cube, 0, -1)
    if cube.shape[:2] != gt.shape:
        raise DatasetError(
            f"Image size {cube.shape[:2]} does not match ground-truth size {gt.shape}. "
            "Check that both files belong to the same scene."
        )
    if cube.size > MAX_CUBE_ELEMENTS:
        raise DatasetError(
            f"The image has {cube.size:,} values, above the {MAX_CUBE_ELEMENTS:,} limit of the free "
            "hosting tier. Crop it or reduce bands before uploading."
        )
    if cube.shape[2] < 3:
        raise DatasetError("The image needs at least 3 spectral bands.")

    if gt.dtype.kind == "f":
        if not np.allclose(gt, np.round(gt)):
            raise DatasetError("Ground-truth values must be whole-number class labels.")
    gt = np.round(gt).astype(np.int32)
    if gt.min() < 0:
        raise DatasetError("Ground-truth labels must be 0 (unlabelled) or positive integers.")

    cube = np.nan_to_num(cube.astype(np.float32, copy=False), copy=False)

    present = [int(v) for v in np.unique(gt) if v > 0]
    if len(present) < 2:
        raise DatasetError("The ground truth needs at least 2 labelled classes (labels > 0).")
    names = {}
    for lab in present:
        if class_names and lab in class_names:
            names[lab] = class_names[lab]
        else:
            names[lab] = f"Class {lab}"

    if wavelengths is not None and len(wavelengths) != cube.shape[2]:
        wavelengths = None

    return Scene(scene_id=scene_id, name=name, cube=cube, gt=gt, class_names=names,
                 wavelengths=wavelengths, info=info, gsd_m=gsd_m)


def load_bundled(key: str) -> Scene:
    if key not in BUNDLED:
        raise DatasetError(f"Unknown dataset '{key}'.")
    info = BUNDLED[key]
    img_path = DATA_DIR / info.image_file
    gt_path = DATA_DIR / info.gt_file
    if not img_path.exists() or not gt_path.exists():
        raise DatasetError(
            f"Bundled files for {info.name} are missing from the data/ folder "
            f"({info.image_file}, {info.gt_file})."
        )
    cube = _pick(_read_mat_arrays(str(img_path)), 3, "image")
    gt = _pick(_read_mat_arrays(str(gt_path)), 2, "ground-truth")
    names = {i + 1: n for i, n in enumerate(info.classes)}
    return build_scene(cube, gt, scene_id=f"bundled:{key}", name=info.name, class_names=names,
                       wavelengths=_WAVELENGTHS[key](), info=info, gsd_m=info.gsd_m)


def load_uploaded(img_bytes: bytes, gt_bytes: bytes, *, scene_id: str, name: str) -> Scene:
    cube = _pick(_read_mat_arrays(img_bytes), 3, "image")
    gt = _pick(_read_mat_arrays(gt_bytes), 2, "ground-truth")
    return build_scene(cube, gt, scene_id=scene_id, name=name)
