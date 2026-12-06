import pandas as pd
import streamlit as st

from core import models, report, ui, viz
from core.controls import prep_controls

t = ui.t


def _artifact(key, build):
    """Build a download payload once per result (reports are slow to render)."""
    store = st.session_state.setdefault("_artifacts", {})
    if key not in store:
        store[key] = build()
    return store[key]


def _model_params(model_key: str) -> dict:
    p = models.DEFAULT_PARAMS[model_key]
    if model_key == "knn":
        k = st.slider(t("k_neighbors"), 1, 25, p["n_neighbors"])
        w = st.radio(t("knn_weights"), ["distance", "uniform"], horizontal=True)
        return {"n_neighbors": k, "weights": w}
    if model_key == "svm":
        c = st.select_slider(t("svm_c"), options=[0.1, 1.0, 10.0, 100.0, 1000.0], value=p["C"])
        return {"C": c, "gamma": "scale"}
    if model_key == "rf":
        n = st.slider(t("rf_trees"), 50, 400, p["n_estimators"], step=50)
        d = st.slider(t("rf_depth"), 0, 50, 0, step=5)
        return {"n_estimators": n, "max_depth": d or None}
    if model_key == "mlp":
        h = st.select_slider(t("mlp_hidden"), options=[32, 64, 128, 256], value=p["hidden"])
        it = st.slider(t("mlp_iter"), 100, 800, p["max_iter"], step=100)
        return {"hidden": h, "max_iter": it}
    return {}


def show_result(scene, r: models.RunResult):
    st.subheader("📊 " + t("results_title") + f" — {r.model_name}")
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("OA", f"{r.oa * 100:.2f}%", help=t("oa"))
    c2.metric("AA", f"{r.aa * 100:.2f}%", help=t("aa"))
    c3.metric(t("kappa"), f"{r.kappa:.3f}")
    c4.metric(t("f1"), f"{r.f1_macro:.3f}")
    c5.metric("⏱️", f"{r.train_seconds:.1f} s", help=t("train_time"))
    info = t("train_px_info", n_train=r.n_train, n_test=r.n_test)
    if r.explained_variance is not None:
        info += " " + t("pca_variance", v=f"{r.explained_variance * 100:.1f}")
    st.caption(info)
    st.caption("⚠️ " + t("random_split_note"))

    tabs = st.tabs(["🧩 " + t("tab_cm"), "📋 " + t("tab_classes"), "🗺️ " + t("tab_maps"),
                    "📥 " + t("tab_downloads")])
    with tabs[0]:
        norm = st.toggle(t("normalize_cm"), value=True, key=f"cmnorm_{scene.scene_id}")
        st.plotly_chart(viz.confusion_figure(r.cm, r.labels, r.class_names, norm,
                                             t("predicted"), t("actual")))
    with tabs[1]:
        df = pd.DataFrame(r.per_class).drop(columns=["Label"])
        st.dataframe(df, hide_index=True,
                     column_config={c: st.column_config.ProgressColumn(c, min_value=0, max_value=1, format="%.3f")
                                    for c in ["Precision", "Recall (accuracy)", "F1"]})
    with tabs[2]:
        a, b = st.columns(2)
        with a:
            st.plotly_chart(viz.label_map_figure(scene.gt, scene.labels, scene.class_names, t("map_gt"),
                                                 height=440), key=f"gtmap_{scene.scene_id}")
        with b:
            if r.pred_map is not None:
                st.plotly_chart(viz.label_map_figure(r.pred_map, r.labels, r.class_names, t("map_pred"),
                                                     height=440), key=f"predmap_{scene.scene_id}")
        st.markdown(viz.legend_html(r.labels, r.class_names), unsafe_allow_html=True)
        c, d = st.columns(2)
        with c:
            st.plotly_chart(viz.error_map_figure(models.error_map(scene, r), t("map_err"), height=440),
                            key=f"errmap_{scene.scene_id}")
        with d:
            st.write("")
            st.info(t("err_legend"))
            st.metric(t("oa"), f"{r.oa * 100:.2f}%")
    with tabs[3]:
        key = (r.created, r.model_key)
        d1, d2, d3 = st.columns(3)
        short = models.MODEL_SHORT[r.model_key]
        base = f"agrispectra_{scene.name.replace(' ', '_')}_{short}"
        d1.download_button("📄 " + t("dl_pdf"), _artifact(key + ("pdf",), lambda: report.build_pdf(scene, r)),
                           file_name=f"{base}_report.pdf", mime="application/pdf")
        d2.download_button("🌐 " + t("dl_html"),
                           _artifact(key + ("html", ui.lang()), lambda: report.build_html(scene, r, ui.lang())),
                           file_name=f"{base}_report.html", mime="text/html")
        d3.download_button("📊 " + t("dl_csv"), _artifact(key + ("csv",), lambda: report.metrics_csv(r)),
                           file_name=f"{base}_metrics.csv", mime="text/csv")
        e1, e2, _ = st.columns(3)
        png = _artifact(key + ("png",), lambda: report.map_png(r))
        if png:
            e1.download_button("🖼️ " + t("dl_map"), png, file_name=f"{base}_map.png", mime="image/png")
        e2.download_button("🧠 " + t("dl_model"), _artifact(key + ("pkl",), r.model_bytes),
                           file_name=f"{base}_model.pkl", mime="application/octet-stream")
        st.caption(t("pkl_note"))


def render():
    st.title("🧠 " + t("train_title"))
    st.caption(t("train_intro"))
    scene = ui.require_scene()
    if scene is None:
        return
    sid = scene.scene_id

    left, right = st.columns([1, 2.2], gap="large")
    with left:
        model_key = st.selectbox(t("model"), list(models.MODEL_NAMES),
                                 index=list(models.MODEL_NAMES).index("svm"),
                                 format_func=models.MODEL_NAMES.get, key="train_model")
        with st.form("train_form", border=True):
            params = _model_params(model_key)
            prep = prep_controls(scene, key_prefix="tr")
            scope = st.radio(t("map_scope"), ["labeled", "full"], horizontal=False,
                             format_func=lambda s: t("scope_labeled") if s == "labeled" else t("scope_full"))
            submitted = st.form_submit_button(t("train_button"), type="primary")

    with right:
        if submitted:
            bar = st.progress(0.0, text=t("status_split"))

            def progress(msg, frac):
                bar.progress(min(max(frac, 0.0), 1.0), text=t("status_" + msg))

            try:
                result = models.run_experiment(scene, model_key, params, prep, map_scope=scope,
                                               progress=progress)
                st.session_state.setdefault("train_results", {})[sid] = result
                st.session_state["_artifacts"] = {}
                bar.empty()
            except Exception as exc:
                bar.empty()
                st.error(t("train_failed", err=f"{type(exc).__name__}: {exc}"))

        result = st.session_state.get("train_results", {}).get(sid)
        if result is None:
            st.info(t("no_result"))
        else:
            show_result(scene, result)


render()
