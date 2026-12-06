import numpy as np
import streamlit as st

from core import models, ui, viz

t = ui.t


def _band_options(scene):
    return list(range(scene.bands))


def _preset_bands(scene, preset: str):
    if scene.wavelengths is None:
        b = scene.bands
        return int(b * 0.75), int(b * 0.5), int(b * 0.25)
    if preset == "cir":
        return scene.nearest_band(800), scene.nearest_band(650), scene.nearest_band(550)
    return scene.nearest_band(640), scene.nearest_band(550), scene.nearest_band(460)


def render():
    st.title("🔬 " + t("explore_title"))
    st.caption(t("explore_intro"))
    scene = ui.require_scene()
    if scene is None:
        return
    sid = scene.scene_id
    fmt_band = scene.band_label
    if scene.wavelengths is not None:
        st.caption("ℹ️ " + t("approx_wl_note"))

    tabs = st.tabs(["🎚️ " + t("tab_band"), "🎨 " + t("tab_rgb"), "🌿 " + t("tab_ndvi"),
                    "🗺️ " + t("tab_gt"), "📈 " + t("tab_spectra"), "🎯 " + t("tab_pixel")])

    # ---------------- single band
    with tabs[0]:
        nir = scene.nearest_band(800)
        band = st.select_slider(t("band_select"), options=_band_options(scene),
                                value=nir if nir is not None else scene.bands // 2, format_func=fmt_band, key=f"band_{sid}")
        c1, c2 = st.columns([3, 2])
        with c1:
            st.plotly_chart(viz.band_figure(scene.cube, band, fmt_band(band)))
        with c2:
            vals = scene.cube[:, :, band]
            st.metric("min", f"{float(vals.min()):,.0f}")
            st.metric("mean", f"{float(vals.mean()):,.1f}")
            st.metric("max", f"{float(vals.max()):,.0f}")

    # ---------------- colour composite
    with tabs[1]:
        presets = ["true", "cir", "custom"] if scene.wavelengths is not None else ["custom"]
        names = {"true": t("preset_true"), "cir": t("preset_cir"), "custom": t("preset_custom")}
        preset = st.radio(t("rgb_preset"), presets, format_func=names.get, horizontal=True,
                          key=f"preset_{sid}")
        r0, g0, b0 = _preset_bands(scene, preset if preset != "custom" else "true")
        if preset == "custom":
            c1, c2, c3 = st.columns(3)
            opts = _band_options(scene)
            r0 = c1.selectbox(t("red_band"), opts, index=r0, format_func=fmt_band, key=f"r_{sid}")
            g0 = c2.selectbox(t("green_band"), opts, index=g0, format_func=fmt_band, key=f"g_{sid}")
            b0 = c3.selectbox(t("blue_band"), opts, index=b0, format_func=fmt_band, key=f"b_{sid}")
        rgb = viz.rgb_composite(scene.cube, r0, g0, b0)
        st.plotly_chart(viz.rgb_figure(rgb, f"R: {fmt_band(r0)} · G: {fmt_band(g0)} · B: {fmt_band(b0)}"))

    # ---------------- NDVI
    with tabs[2]:
        st.info(t("ndvi_explain"))
        red_d, nir_d = models.default_ndvi_bands(scene)
        if scene.wavelengths is None:
            st.caption(t("no_wavelengths"))
        c1, c2 = st.columns(2)
        opts = _band_options(scene)
        red = c1.selectbox(t("ndvi_red"), opts, index=red_d, format_func=fmt_band, key=f"ndvi_r_{sid}")
        nir = c2.selectbox(t("ndvi_nir"), opts, index=nir_d, format_func=fmt_band, key=f"ndvi_n_{sid}")
        nd = models.ndvi(scene, red, nir)
        m1, m2 = st.columns(2)
        m1.metric(t("ndvi_mean"), f"{float(nd.mean()):.3f}")
        m2.metric(t("veg_cover"), f"{float((nd > 0.3).mean()) * 100:.1f}%")
        st.plotly_chart(viz.ndvi_figure(nd, "NDVI"))

    # ---------------- ground truth
    with tabs[3]:
        c1, c2 = st.columns([3, 2])
        with c1:
            st.plotly_chart(viz.label_map_figure(scene.gt, scene.labels, scene.class_names, t("map_gt")))
            st.markdown(viz.legend_html(scene.labels, scene.class_names), unsafe_allow_html=True)
        with c2:
            st.markdown(f"**{t('class_distribution')}**")
            st.plotly_chart(viz.class_distribution_figure(scene.class_counts(), scene.labels,
                                                          scene.class_names, t("pixels")))

    # ---------------- spectral signatures
    with tabs[4]:
        st.caption(t("spectra_explain"))
        default_sel = scene.labels[: min(5, len(scene.labels))]
        sel = st.multiselect(t("spectra_classes"), scene.labels, default=default_sel,
                             format_func=lambda l: scene.class_names[l], key=f"spec_sel_{sid}")
        show_std = st.toggle(t("spectra_std"), value=False, key=f"spec_std_{sid}")
        if sel:
            x_title = t("wavelength_nm") if scene.wavelengths is not None else t("band_index")
            st.plotly_chart(viz.spectra_figure(scene.cube, scene.gt, scene.labels, sel, scene.class_names,
                                               scene.wavelengths, show_std, x_title, t("reflectance")))

    # ---------------- pixel inspector
    with tabs[5]:
        c1, c2 = st.columns(2)
        labeled = np.argwhere(scene.gt > 0)
        r_def, c_def = (int(labeled[len(labeled) // 2][0]), int(labeled[len(labeled) // 2][1])) \
            if len(labeled) else (scene.height // 2, scene.width // 2)
        row = c1.number_input(t("pixel_row"), 0, scene.height - 1, r_def, key=f"px_r_{sid}")
        col = c2.number_input(t("pixel_col"), 0, scene.width - 1, c_def, key=f"px_c_{sid}")
        lab = int(scene.gt[row, col])
        st.markdown("**" + t("pixel_label", name=scene.class_names.get(lab, t("unlabeled"))) + "**")
        a, b = st.columns([2, 3])
        with a:
            rr, gg, bb = _preset_bands(scene, "true")
            st.plotly_chart(viz.location_marker_figure(viz.rgb_composite(scene.cube, rr, gg, bb),
                                                       int(row), int(col), f"({row}, {col})"))
        with b:
            x_title = t("wavelength_nm") if scene.wavelengths is not None else t("band_index")
            st.plotly_chart(viz.pixel_spectrum_figure(scene.cube, int(row), int(col), scene.wavelengths,
                                                      x_title, t("reflectance")))


render()
