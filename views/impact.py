import pandas as pd
import streamlit as st

from core import branding, models, ui, viz

t = ui.t


def _goal_cards(goals):
    cols = st.columns(len(goals))
    for col, g in zip(cols, goals):
        info = branding.SDG[g]
        with col:
            st.markdown(ui.card(f"SDG {g} · {t(info['key'] + '_t')}", t(info["key"] + "_b"), info["color"]),
                        unsafe_allow_html=True)


def render():
    st.title("🌍 " + t("impact_title"))
    st.caption(t("impact_intro"))

    st.subheader(t("core_goals"))
    _goal_cards(branding.CORE_SDGS)
    st.write("")
    st.subheader(t("supporting_goals"))
    _goal_cards(branding.SUPPORTING_SDGS)

    st.divider()
    st.subheader("📐 " + t("scene_indicators"))
    st.caption(t("indicator_note"))
    scene = ui.require_scene()
    if scene is None:
        return
    if scene.info:
        st.markdown(f"{t('dataset_sdgs')}: " + ui.sdg_badges(scene.info.sdgs), unsafe_allow_html=True)

    red, nir = models.default_ndvi_bands(scene)
    nd = models.ndvi(scene, red, nir)
    gsd = scene.gsd_m
    c1, c2, c3 = st.columns(3)
    c1.metric(t("ndvi_mean"), f"{float(nd.mean()):.3f}")
    c2.metric(t("veg_cover"), f"{float((nd > 0.3).mean()) * 100:.1f}%")
    if gsd is None:
        gsd = c3.number_input(t("gsd_input"), 0.1, 1000.0, 10.0, step=0.5, key=f"gsd_{scene.scene_id}")

    result = st.session_state.get("train_results", {}).get(scene.scene_id)
    sources = ["gt"] + (["pred"] if result is not None and result.pred_map is not None else [])
    src = st.radio(t("area_from"), sources, horizontal=True,
                   format_func=lambda s: t("area_source_gt") if s == "gt" else
                   f"{t('area_source_pred')} ({result.model_name})", key=f"area_src_{scene.scene_id}")
    label_map = scene.gt if src == "gt" else result.pred_map
    rows = models.class_area_table(label_map, scene.class_names, float(gsd))
    total = sum(r["Area (ha)"] for r in rows)
    if scene.gsd_m is not None:
        c3.metric(t("total_area"), f"{total:,.1f} ha")
    else:
        st.metric(t("total_area"), f"{total:,.1f} ha")

    a, b = st.columns([2, 3])
    with a:
        st.dataframe(pd.DataFrame(rows), hide_index=True)
    with b:
        st.plotly_chart(viz.area_figure(rows, t("area_chart")))


render()
