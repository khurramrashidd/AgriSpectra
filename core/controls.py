"""Widgets shared by the Train and Compare pages."""
import streamlit as st

from . import models
from .ui import t


def prep_controls(scene, *, key_prefix: str) -> models.PrepConfig:
    """Shared preprocessing + split controls (used by Train and Compare)."""
    st.markdown(f"**{t('prep_title')}**")
    standardize = st.checkbox(t("standardize"), value=True, key=f"{key_prefix}_std")
    use_pca = st.checkbox(t("use_pca"), value=False, key=f"{key_prefix}_pca")
    max_pca = max(4, min(60, scene.bands - 1))
    n_pca = st.slider(t("pca_n"), 3, max_pca, min(30, max_pca),
                      key=f"{key_prefix}_pcan_{scene.bands}")
    st.markdown(f"**{t('split_title')}**")
    frac = st.slider(t("train_frac"), 0.05, 0.90, 0.20, step=0.05, key=f"{key_prefix}_frac")
    max_train = st.number_input(t("max_train"), 500, 50000, 5000, step=500, key=f"{key_prefix}_max")
    seed = st.number_input(t("seed"), 0, 9999, 42, key=f"{key_prefix}_seed")
    return models.PrepConfig(train_frac=float(frac), max_train=int(max_train), standardize=standardize,
                             pca_components=int(n_pca) if use_pca else 0, seed=int(seed))
