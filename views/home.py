import html

import streamlit as st

from core import branding, ui

t = ui.t


def render():
    st.markdown(
        f"""<div class="as-hero"><h1>{html.escape(t('home_hero_title'))}</h1>
        <p>{html.escape(t('home_hero_body'))}</p>
        <div style="margin-top:14px">{ui.sdg_badges(branding.CORE_SDGS + branding.SUPPORTING_SDGS)}</div>
        </div>""",
        unsafe_allow_html=True,
    )

    st.subheader(t("home_how"))
    steps = [
        ("step1_t", "step1_b", "views/home.py", "🗂️"),
        ("step2_t", "step2_b", "views/explore.py", "🔬"),
        ("step3_t", "step3_b", "views/train.py", "🧠"),
        ("step4_t", "step4_b", "views/compare.py", "⚖️"),
    ]
    cols = st.columns(4)
    for col, (tk, bk, page, icon) in zip(cols, steps):
        with col:
            st.markdown(ui.card(f"{icon} {t(tk)}", t(bk)), unsafe_allow_html=True)
            if page != "views/home.py":
                st.page_link(page, label=t("open_page") + " →")

    st.write("")
    left, right = st.columns([3, 2], gap="large")
    with left:
        st.subheader(t("current_dataset"))
        scene = ui.require_scene()
        if scene is not None:
            c1, c2, c3, c4 = st.columns(4)
            c1.metric(t("size"), f"{scene.height}×{scene.width}")
            c2.metric(t("bands"), scene.bands)
            c3.metric(t("classes"), scene.n_classes)
            c4.metric(t("labeled_px"), f"{scene.n_labeled:,}")
            if scene.info:
                info = scene.info
                st.markdown(
                    f"**{t('sensor')}:** {info.sensor} · **{t('location')}:** {info.location} · "
                    f"**{t('year')}:** {info.year}  \n**{t('pixel_size')}:** {info.gsd_m} m · "
                    f"**{t('spectral_range')}:** {info.spectral_range}")
                st.markdown(f"{t('dataset_sdgs')}: " + ui.sdg_badges(info.sdgs), unsafe_allow_html=True)
        with st.expander("💡 " + t("what_is_hsi_t"), expanded=True):
            st.write(t("what_is_hsi_b"))
    with right:
        st.subheader("🌦️ " + t("weather_title"))
        ui.weather_card(full=True)


render()
