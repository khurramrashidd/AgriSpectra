import pandas as pd
import streamlit as st

from core import models, report, ui, viz
from core.controls import prep_controls

t = ui.t


def _artifact(key, build):
    store = st.session_state.setdefault("_cmp_artifacts", {})
    if key not in store:
        store[key] = build()
    return store[key]


def render():
    st.title("⚖️ " + t("compare_title"))
    st.caption(t("compare_intro"))
    scene = ui.require_scene()
    if scene is None:
        return
    sid = scene.scene_id

    left, right = st.columns([1, 2.2], gap="large")
    with left:
        with st.form("compare_form", border=True):
            chosen = st.multiselect(t("compare_models"), list(models.MODEL_NAMES),
                                    default=["knn", "rf", "svm"], format_func=models.MODEL_NAMES.get)
            prep = prep_controls(scene, key_prefix="cmp")
            submitted = st.form_submit_button(t("compare_button"), type="primary")
        st.caption(t("compare_defaults_note"))

    with right:
        if submitted:
            if len(chosen) < 2:
                st.warning(t("compare_need_two"))
            else:
                bar = st.progress(0.0)
                results = []
                try:
                    split = models.make_split(scene, prep)  # identical split for every model
                    for i, key in enumerate(chosen):
                        bar.progress(i / len(chosen),
                                     text=t("compare_running", name=models.MODEL_NAMES[key], i=i + 1, n=len(chosen)))
                        results.append(models.run_experiment(scene, key, {}, prep, map_scope="labeled",
                                                             split=split))
                    bar.empty()
                    st.session_state.setdefault("compare_results", {})[sid] = results
                    st.session_state["_cmp_artifacts"] = {}
                except Exception as exc:
                    bar.empty()
                    st.error(t("train_failed", err=f"{type(exc).__name__}: {exc}"))

        results = st.session_state.get("compare_results", {}).get(sid)
        if not results:
            st.info(t("no_compare"))
            return

        rows = sorted((r.summary_row() for r in results), key=lambda d: -d["OA (%)"])
        best = rows[0]
        st.success("🏆 " + t("compare_best", name=best["Model"], oa=f"{best['OA (%)']:.2f}"))
        st.dataframe(pd.DataFrame(rows), hide_index=True)
        c1, c2 = st.columns([3, 2])
        with c1:
            st.plotly_chart(viz.compare_figure(rows, t("compare_chart_acc")))
        with c2:
            st.plotly_chart(viz.time_figure(rows, t("compare_chart_time")))

        st.subheader("🗺️ " + t("compare_maps"))
        ordered = sorted(results, key=lambda r: -r.oa)
        cols = st.columns(min(3, len(ordered)))
        for i, r in enumerate(ordered):
            with cols[i % len(cols)]:
                st.plotly_chart(viz.label_map_figure(r.pred_map, r.labels, r.class_names,
                                                     f"{models.MODEL_SHORT[r.model_key]} · OA {r.oa * 100:.1f}%",
                                                     height=360, show_legend=False, max_px=40_000),
                                key=f"cmpmap_{sid}_{r.model_key}")

        st.markdown(viz.legend_html(ordered[0].labels, ordered[0].class_names), unsafe_allow_html=True)

        st.subheader("📥 " + t("tab_downloads"))
        key = tuple((r.created, r.model_key) for r in results)
        base = f"agrispectra_{scene.name.replace(' ', '_')}_comparison"
        d1, d2, d3 = st.columns(3)
        d1.download_button("📄 " + t("dl_pdf"), _artifact(key + ("pdf",), lambda: report.build_compare_pdf(scene, results)),
                           file_name=f"{base}.pdf", mime="application/pdf")
        d2.download_button("🌐 " + t("dl_html"),
                           _artifact(key + ("html", ui.lang()), lambda: report.build_compare_html(scene, results, ui.lang())),
                           file_name=f"{base}.html", mime="text/html")
        d3.download_button("📊 " + t("dl_csv"), _artifact(key + ("csv",), lambda: report.compare_csv(results)),
                           file_name=f"{base}.csv", mime="text/csv")


render()
