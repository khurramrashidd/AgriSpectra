"""AgriSpectra - hyperspectral crop & land-cover analysis, by Ibtidaa Tech.

Entry point for Streamlit:  streamlit run app.py
"""
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="AgriSpectra · Ibtidaa Tech",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="auto",
    menu_items={
        "About": "AgriSpectra by Ibtidaa Tech — From Beginning to Impact. https://ibtidaatech.com",
        "Report a bug": "mailto:ibtidaatech@gmail.com",
    },
)

from core import branding, ui  # noqa: E402  (after set_page_config)

ROOT = Path(__file__).resolve().parent
LOGO = ROOT / "assets" / "logo.png"
if LOGO.exists():
    st.logo(str(LOGO), link=branding.COMPANY_SITE, size="large")

ui.inject_css()

t = ui.t
pages = [
    st.Page("views/home.py", title=t("nav_home"), icon="🏠", url_path="home", default=True),
    st.Page("views/explore.py", title=t("nav_explore"), icon="🔬", url_path="explore"),
    st.Page("views/train.py", title=t("nav_train"), icon="🧠", url_path="train"),
    st.Page("views/compare.py", title=t("nav_compare"), icon="⚖️", url_path="compare"),
    st.Page("views/impact.py", title=t("nav_impact"), icon="🌍", url_path="impact"),
    st.Page("views/about.py", title=t("nav_about"), icon="ℹ️", url_path="about"),
]
nav = st.navigation(pages, position="sidebar")

# Sidebar: language, dataset, then live weather/time.
ui.sidebar_data()
st.sidebar.divider()
st.sidebar.markdown(f"**🌦️ {t('weather_title')}**")
card_slot = st.sidebar.container()          # drawn after the controls so it never lags a click
location_box = st.sidebar.expander("📍 " + t("location"), expanded=False)
ui.location_controls(location_box)
with card_slot:
    ui.weather_card(full=False)

ui.header()
nav.run()
ui.footer()
