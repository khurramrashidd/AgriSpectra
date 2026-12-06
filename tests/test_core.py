"""Fast checks of data loading, models, reports, weather helpers and translations."""
import re
from pathlib import Path

import numpy as np
import pytest

from core import datasets, i18n, models, report, weather

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def pines():
    return datasets.load_bundled("indian_pines")


@pytest.mark.parametrize("key,shape,k", [("indian_pines", (145, 145, 200), 16),
                                         ("salinas", (512, 217, 204), 16),
                                         ("pavia_u", (610, 340, 103), 9)])
def test_bundled_datasets(key, shape, k):
    s = datasets.load_bundled(key)
    assert s.cube.shape == shape and s.cube.dtype == np.float32
    assert s.n_classes == k and len(s.wavelengths) == shape[2]
    assert s.gt.shape == shape[:2]


def test_band_first_cube_is_accepted():
    cube = np.random.rand(5, 10, 12).astype(np.float32)  # (B, H, W)
    gt = np.zeros((10, 12), int); gt[:5] = 1; gt[5:] = 2
    s = datasets.build_scene(cube, gt, scene_id="x", name="x")
    assert s.cube.shape == (10, 12, 5)


def test_shape_mismatch_is_reported():
    with pytest.raises(datasets.DatasetError):
        datasets.build_scene(np.zeros((10, 10, 5)), np.ones((9, 10)), scene_id="x", name="x")


def test_single_class_rejected():
    with pytest.raises(datasets.DatasetError):
        datasets.build_scene(np.zeros((4, 4, 5)), np.ones((4, 4)), scene_id="x", name="x")


@pytest.mark.parametrize("key", list(models.MODEL_NAMES))
def test_every_model_trains(pines, key):
    prep = models.PrepConfig(train_frac=0.2, max_train=800, pca_components=20 if key == "gnb" else 0)
    r = models.run_experiment(pines, key, {}, prep, map_scope="labeled")
    assert 0.3 < r.oa <= 1 and -1 <= r.kappa <= 1
    assert r.pred_map.shape == pines.gt.shape
    assert (r.pred_map[pines.gt == 0] == 0).all()
    assert r.n_train == 800
    assert r.model_bytes()[:1] == b"\x80"


def test_pca_is_fitted_on_train_only(pines):
    prep = models.PrepConfig(max_train=500, pca_components=10)
    r = models.run_experiment(pines, "knn", {}, prep, map_scope=None)
    assert r.pipeline.named_steps["pca"].n_samples_ == 500  # not all labelled pixels


def test_full_scene_map(pines):
    r = models.run_experiment(pines, "gnb", {}, models.PrepConfig(max_train=500), map_scope="full")
    assert (r.pred_map > 0).all()


def test_reports(pines):
    r = models.run_experiment(pines, "rf", {"n_estimators": 50}, models.PrepConfig(max_train=600))
    pdf = report.build_pdf(pines, r)
    assert pdf[:4] == b"%PDF" and len(pdf) > 20_000
    for lang in i18n.LANGUAGES:
        h = report.build_html(pines, r, lang).decode()
        assert "<img" in h and (('dir="rtl"' in h) == (lang == "ur"))
    assert report.metrics_csv(r).decode("utf-8-sig").startswith("# Summary")
    r2 = models.run_experiment(pines, "knn", {}, models.PrepConfig(max_train=600))
    assert report.build_compare_pdf(pines, [r, r2])[:4] == b"%PDF"
    assert report.build_compare_html(pines, [r, r2], "hi")
    assert report.compare_csv([r, r2])


def test_area_and_ndvi(pines):
    rows = models.class_area_table(pines.gt, pines.class_names, 20.0)
    assert abs(sum(r["Share (%)"] for r in rows) - 100) < 0.1
    red, nir = models.default_ndvi_bands(pines)
    nd = models.ndvi(pines, red, nir)
    assert nd.shape == pines.gt.shape and -1 <= nd.min() and nd.max() <= 1


def test_weather_helpers():
    assert weather.parse_geolocation(None) == (None, None)
    assert weather.parse_geolocation({"coords": {"latitude": 19.1, "longitude": 72.9}})[0] == (19.1, 72.9)
    assert weather.parse_geolocation({"error": {"code": 1, "message": "denied"}}) == (None, "denied")
    fc = {"current": {"wind_speed_10m": 5}, "daily": {"precipitation_probability_max": [80],
                                                      "temperature_2m_max": [30]}}
    assert weather.farm_hint(fc)[0] == "hint_rain"
    fc["daily"]["precipitation_probability_max"] = [10]
    fc["current"]["wind_speed_10m"] = 25
    assert weather.farm_hint(fc)[0] == "hint_wind"
    assert weather.describe_code(None)[0] == "wx_cloudy"
    for code in (0, 3, 61, 95):
        assert weather.describe_code(code)[0] in i18n.S


def test_translations_complete():
    for key, entry in i18n.S.items():
        assert set(entry) == {"en", "hi", "ur"}, key
        en_fields = set(re.findall(r"{(\w+)", entry["en"]))
        for lang in ("hi", "ur"):
            assert set(re.findall(r"{(\w+)", entry[lang])) == en_fields, (key, lang)


def test_every_used_key_exists():
    pattern = re.compile(r"""\bt\(\s*["']([a-z0-9_]+)["']""")
    used = set()
    for path in list((ROOT / "views").glob("*.py")) + list((ROOT / "core").glob("*.py")) + [ROOT / "app.py"]:
        used |= set(pattern.findall(path.read_text(encoding="utf-8")))
    # keys built dynamically
    used |= {f"sdg{g}_t" for g in (2, 9, 11, 13, 15)} | {f"sdg{g}_b" for g in (2, 9, 11, 13, 15)}
    used |= {f"status_{s}" for s in ("split", "train", "predict", "map", "done")}
    used |= {f"new_{i}" for i in range(1, 7)}
    missing = sorted(k for k in used if k not in i18n.S and not k.endswith("_"))
    assert not missing, missing
