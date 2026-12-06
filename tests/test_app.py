"""End-to-end UI checks with Streamlit's AppTest (no browser needed)."""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parent.parent / "app.py")
PAGES = ["views/home.py", "views/explore.py", "views/train.py", "views/compare.py",
         "views/impact.py", "views/about.py"]
TIMEOUT = 180


def _app(lang="en", dataset="indian_pines"):
    at = AppTest.from_file(APP, default_timeout=TIMEOUT)
    at.session_state["lang"] = lang
    at.session_state["dataset"] = dataset
    return at


@pytest.mark.parametrize("lang", ["en", "hi", "ur"])
@pytest.mark.parametrize("page", PAGES)
def test_pages_render(page, lang):
    at = _app(lang)
    at.run()
    at.switch_page(page).run()
    assert not at.exception, [e.value for e in at.exception]


@pytest.mark.parametrize("dataset", ["salinas", "pavia_u", "upload"])
def test_other_datasets_explore(dataset):
    at = _app(dataset=dataset)
    at.run()
    at.switch_page("views/explore.py").run()
    assert not at.exception, [e.value for e in at.exception]


def test_train_flow_and_results_persist():
    at = _app()
    at.run()
    at.switch_page("views/train.py").run()
    at.number_input(key="tr_max").set_value(800)
    at.button[0].click().run()  # form submit
    assert not at.exception, [e.value for e in at.exception]
    assert "train_results" in at.session_state
    assert any("%" in m.value for m in at.metric)
    # results survive a rerun triggered by another widget (old app lost them)
    at.toggle(key="cmnorm_bundled:indian_pines").set_value(False).run()
    assert not at.exception
    assert any("%" in m.value for m in at.metric)
    # results are used on the Impact page
    at.switch_page("views/impact.py").run()
    assert not at.exception
    assert len(at.radio[0].options) == 2


def test_compare_flow():
    at = _app("hi")
    at.run()
    at.switch_page("views/compare.py").run()
    at.number_input(key="cmp_max").set_value(800)
    at.button[0].click().run()
    assert not at.exception, [e.value for e in at.exception]
    assert len(at.session_state["compare_results"]["bundled:indian_pines"]) == 3
