"""Plotly figures for the UI and Matplotlib PNGs for downloads/reports."""
from __future__ import annotations

import io
from typing import Optional, Sequence

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import plotly.express as px  # noqa: E402
import plotly.graph_objects as go  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

from .branding import BRAND  # noqa: E402

# 20 visually distinct colours (Sasha Trubetskoy palette, slightly tuned)
CLASS_COLORS = [
    "#E6194B", "#3CB44B", "#FFE119", "#4363D8", "#F58231", "#911EB4", "#42D4F4", "#F032E6",
    "#BFEF45", "#FABED4", "#469990", "#DCBEFF", "#9A6324", "#FFFAC8", "#800000", "#AAFFC3",
    "#808000", "#FFD8B1", "#000075", "#A9A9A9",
]
BACKGROUND = "#E5E7EB"
MAX_DISPLAY_PX = 120_000  # heatmaps above this are thinned for the browser (display only)


def class_color(i: int) -> str:
    return CLASS_COLORS[i % len(CLASS_COLORS)]


def _layout(fig: go.Figure, height: int = 460, title: Optional[str] = None) -> go.Figure:
    fig.update_layout(
        height=height, margin=dict(l=10, r=10, t=40 if title else 10, b=10),
        title=dict(text=title, x=0.01, font=dict(size=15)) if title else None,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, Segoe UI, Noto Sans, sans-serif", color=BRAND["ink"]),
    )
    return fig


def _image_axes(fig: go.Figure) -> go.Figure:
    fig.update_xaxes(showticklabels=False, showgrid=False, zeroline=False)
    fig.update_yaxes(showticklabels=False, showgrid=False, zeroline=False, autorange="reversed",
                     scaleanchor="x", scaleratio=1)
    return fig


def _stride(h: int, w: int, max_px: int = MAX_DISPLAY_PX) -> int:
    s = 1
    while (h // s) * (w // s) > max_px:
        s += 1
    return s


def stretch(band: np.ndarray, lo: float = 2, hi: float = 98) -> np.ndarray:
    a, b = np.percentile(band, [lo, hi])
    if b - a < 1e-9:
        return np.zeros_like(band, dtype=np.uint8)
    return (np.clip((band - a) / (b - a), 0, 1) * 255).astype(np.uint8)


def rgb_composite(cube: np.ndarray, r: int, g: int, b: int) -> np.ndarray:
    return np.dstack([stretch(cube[:, :, r]), stretch(cube[:, :, g]), stretch(cube[:, :, b])])


# ---------------------------------------------------------------- plotly figures
def band_figure(cube: np.ndarray, band: int, title: str, cmap: str = "viridis") -> go.Figure:
    img = stretch(cube[:, :, band])
    rgb = (plt.get_cmap(cmap)(img / 255.0)[:, :, :3] * 255).astype(np.uint8)
    fig = px.imshow(rgb, binary_string=True)
    fig.update_traces(hovertemplate="row %{y}, col %{x}<extra></extra>")
    return _layout(_image_axes(fig), title=title)


def rgb_figure(rgb: np.ndarray, title: str) -> go.Figure:
    fig = px.imshow(rgb, binary_string=True)
    fig.update_traces(hovertemplate="row %{y}, col %{x}<extra></extra>")
    return _layout(_image_axes(fig), title=title)


def _discrete_scale(colors: Sequence[str]) -> list:
    n = len(colors)
    scale = []
    for i, c in enumerate(colors):
        scale.append([i / n, c])
        scale.append([(i + 1) / n, c])
    return scale


def label_map_figure(label_map: np.ndarray, labels: list[int], names: dict[int, str],
                     title: str, height: int = 480, show_legend: bool = False,
                     max_px: int = MAX_DISPLAY_PX) -> go.Figure:
    """Discrete class map. Pixels with label 0 are drawn as background."""
    lut = np.zeros(int(max(labels + [int(label_map.max())])) + 1, dtype=np.int32)
    for i, lab in enumerate(labels):
        lut[lab] = i + 1
    idx_map = lut[label_map]
    s = _stride(*idx_map.shape, max_px=max_px)
    z = idx_map[::s, ::s]
    ys = np.arange(0, idx_map.shape[0], s)[: z.shape[0]]
    xs = np.arange(0, idx_map.shape[1], s)[: z.shape[1]]
    colors = [BACKGROUND] + [class_color(i) for i in range(len(labels))]
    names_list = ["—"] + [names.get(l, f"Class {l}") for l in labels]
    custom = np.asarray(names_list, dtype=object)[z]
    fig = go.Figure(go.Heatmap(
        z=z, x=xs, y=ys, customdata=custom, colorscale=_discrete_scale(colors),
        zmin=-0.5, zmax=len(labels) + 0.5, showscale=show_legend,
        hovertemplate="row %{y}, col %{x}<br><b>%{customdata}</b><extra></extra>",
        colorbar=dict(tickvals=list(range(1, len(labels) + 1)), ticktext=names_list[1:],
                      len=1.0, thickness=14, tickfont=dict(size=10), outlinewidth=0),
    ))
    return _layout(_image_axes(fig), height=height, title=title)


def legend_html(labels: list[int], names: dict[int, str]) -> str:
    """Colour-chip legend shown under class maps (keeps the maps themselves full size)."""
    import html as _html
    chips = "".join(
        f'<span style="display:inline-flex;align-items:center;gap:6px;margin:3px 12px 3px 0;'
        f'font-size:12.5px"><span style="width:13px;height:13px;border-radius:3px;'
        f'background:{class_color(i)};border:1px solid rgba(0,0,0,.15)"></span>'
        f'{_html.escape(names.get(l, f"Class {l}"))}</span>'
        for i, l in enumerate(labels))
    return f'<div style="line-height:1.6">{chips}</div>'


def error_map_figure(err: np.ndarray, title: str, height: int = 480) -> go.Figure:
    s = _stride(*err.shape)
    z = err[::s, ::s]
    ys = np.arange(0, err.shape[0], s)[: z.shape[0]]
    xs = np.arange(0, err.shape[1], s)[: z.shape[1]]
    fig = go.Figure(go.Heatmap(
        z=z, x=xs, y=ys, colorscale=_discrete_scale([BACKGROUND, "#16A34A", "#DC2626"]),
        zmin=-0.5, zmax=2.5, showscale=False,
        hovertemplate="row %{y}, col %{x}<extra></extra>",
    ))
    return _layout(_image_axes(fig), height=height, title=title)


def ndvi_figure(ndvi: np.ndarray, title: str) -> go.Figure:
    s = _stride(*ndvi.shape)
    z = np.round(ndvi[::s, ::s], 3)
    ys = np.arange(0, ndvi.shape[0], s)[: z.shape[0]]
    xs = np.arange(0, ndvi.shape[1], s)[: z.shape[1]]
    fig = go.Figure(go.Heatmap(
        z=z, x=xs, y=ys, colorscale="RdYlGn", zmin=-1, zmax=1,
        colorbar=dict(title="NDVI", thickness=14, outlinewidth=0),
        hovertemplate="row %{y}, col %{x}<br>NDVI %{z:.3f}<extra></extra>",
    ))
    return _layout(_image_axes(fig), title=title)


def class_distribution_figure(counts: dict[int, int], labels: list[int], names: dict[int, str],
                              x_title: str) -> go.Figure:
    ys = [names.get(l, f"Class {l}") for l in labels]
    xs = [counts.get(l, 0) for l in labels]
    fig = go.Figure(go.Bar(
        x=xs, y=ys, orientation="h",
        marker_color=[class_color(i) for i in range(len(labels))],
        hovertemplate="%{y}: %{x:,}<extra></extra>",
    ))
    fig.update_yaxes(autorange="reversed")
    fig.update_xaxes(title=x_title, gridcolor="#e5e7eb")
    return _layout(fig, height=max(300, 26 * len(labels) + 60))


def spectra_figure(cube: np.ndarray, gt: np.ndarray, labels: list[int], selected: list[int],
                   names: dict[int, str], wavelengths: Optional[np.ndarray], show_std: bool,
                   x_title: str, y_title: str, max_samples: int = 4000) -> go.Figure:
    bands = cube.shape[2]
    x = wavelengths if wavelengths is not None else np.arange(bands)
    flat = cube.reshape(-1, bands)
    flat_gt = gt.reshape(-1)
    rng = np.random.default_rng(0)
    fig = go.Figure()
    for lab in selected:
        i = labels.index(lab)
        idx = np.flatnonzero(flat_gt == lab)
        if len(idx) == 0:
            continue
        if len(idx) > max_samples:
            idx = rng.choice(idx, max_samples, replace=False)
        spec = flat[idx]
        mean, std = spec.mean(0), spec.std(0)
        color = class_color(i)
        name = names.get(lab, f"Class {lab}")
        if show_std:
            fig.add_trace(go.Scatter(
                x=np.concatenate([x, x[::-1]]), y=np.concatenate([mean + std, (mean - std)[::-1]]),
                fill="toself", fillcolor=color, opacity=0.15, line=dict(width=0),
                hoverinfo="skip", showlegend=False))
        fig.add_trace(go.Scatter(x=x, y=mean, mode="lines", name=name,
                                 line=dict(color=color, width=2)))
    fig.update_xaxes(title=x_title, gridcolor="#e5e7eb")
    fig.update_yaxes(title=y_title, gridcolor="#e5e7eb")
    fig.update_layout(legend=dict(orientation="h", y=-0.25))
    return _layout(fig, height=480)


def pixel_spectrum_figure(cube: np.ndarray, row: int, col: int,
                          wavelengths: Optional[np.ndarray], x_title: str, y_title: str) -> go.Figure:
    bands = cube.shape[2]
    x = wavelengths if wavelengths is not None else np.arange(bands)
    fig = go.Figure(go.Scatter(x=x, y=cube[row, col, :], mode="lines",
                               line=dict(color=BRAND["primary"], width=2), name=f"({row}, {col})"))
    fig.update_xaxes(title=x_title, gridcolor="#e5e7eb")
    fig.update_yaxes(title=y_title, gridcolor="#e5e7eb")
    return _layout(fig, height=360)


def location_marker_figure(base_rgb: np.ndarray, row: int, col: int, title: str) -> go.Figure:
    fig = rgb_figure(base_rgb, title)
    fig.add_trace(go.Scatter(x=[col], y=[row], mode="markers",
                             marker=dict(symbol="x", size=14, color="#FF1744",
                                         line=dict(width=2, color="white")),
                             hoverinfo="skip", showlegend=False))
    return fig


def confusion_figure(cm: np.ndarray, labels: list[int], names: dict[int, str], normalize: bool,
                     x_title: str, y_title: str) -> go.Figure:
    ticks = [names.get(l, f"Class {l}") for l in labels]
    if normalize:
        with np.errstate(divide="ignore", invalid="ignore"):
            z = np.where(cm.sum(1, keepdims=True) > 0, cm / cm.sum(1, keepdims=True) * 100, 0)
        text = np.vectorize(lambda v: f"{v:.0f}" if v >= 0.5 else "")(z)
    else:
        z = cm
        text = np.vectorize(lambda v: f"{v}" if v else "")(cm)
    fig = go.Figure(go.Heatmap(
        z=z, x=ticks, y=ticks, colorscale="Blues", text=text, texttemplate="%{text}",
        textfont=dict(size=10), showscale=False,
        hovertemplate=f"{y_title}: %{{y}}<br>{x_title}: %{{x}}<br>%{{z}}<extra></extra>",
    ))
    fig.update_xaxes(title=x_title, tickangle=-40, tickfont=dict(size=10))
    fig.update_yaxes(title=y_title, autorange="reversed", tickfont=dict(size=10))
    return _layout(fig, height=max(420, 34 * len(labels) + 160))


def _short(name: str) -> str:
    return name.split(" (")[0].replace("Support Vector Machine", "SVM").replace(
        "k-Nearest Neighbours", "kNN").replace("Gaussian Naive Bayes", "Naive Bayes")


def compare_figure(rows: list[dict], title: str) -> go.Figure:
    models = [_short(r["Model"]) for r in rows]
    fig = go.Figure()
    palette = [BRAND["primary"], BRAND["accent"], BRAND["green"]]
    for metric, color in zip(["OA (%)", "AA (%)", "Kappa"], palette):
        vals = [r[metric] * (100 if metric == "Kappa" else 1) for r in rows]
        fig.add_trace(go.Bar(name=metric if metric != "Kappa" else "Kappa ×100", x=models, y=vals,
                             marker_color=color, text=[f"{v:.1f}" for v in vals],
                             textposition="outside"))
    fig = _layout(fig, height=420, title=title)
    fig.update_layout(barmode="group", legend=dict(orientation="h", y=-0.12, x=0),
                      margin=dict(l=10, r=10, t=40, b=60))
    fig.update_yaxes(range=[0, 110], gridcolor="#e5e7eb")
    return fig


def time_figure(rows: list[dict], title: str) -> go.Figure:
    models = [_short(r["Model"]) for r in rows]
    fig = go.Figure()
    fig.add_trace(go.Bar(name="Train", x=models, y=[r["Train (s)"] for r in rows],
                         marker_color=BRAND["primary"]))
    fig.add_trace(go.Bar(name="Predict", x=models, y=[r["Predict (s)"] for r in rows],
                         marker_color=BRAND["accent"]))
    fig = _layout(fig, height=420, title=title)
    fig.update_layout(barmode="stack", legend=dict(orientation="h", y=-0.12, x=0),
                      margin=dict(l=10, r=10, t=40, b=60))
    fig.update_yaxes(gridcolor="#e5e7eb")
    return fig


def area_figure(rows: list[dict], x_title: str) -> go.Figure:
    fig = go.Figure(go.Bar(x=[r["Area (ha)"] for r in rows], y=[r["Class"] for r in rows],
                           orientation="h", marker_color=BRAND["green"],
                           hovertemplate="%{y}: %{x:,.2f} ha<extra></extra>"))
    fig.update_yaxes(autorange="reversed")
    fig.update_xaxes(title=x_title, gridcolor="#e5e7eb")
    return _layout(fig, height=max(300, 26 * len(rows) + 60))


# ---------------------------------------------------------------- matplotlib PNGs
def _png(fig) -> bytes:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    return buf.getvalue()


def label_map_png(label_map: np.ndarray, labels: list[int], names: dict[int, str], title: str) -> bytes:
    lut = np.zeros(int(max(labels + [int(label_map.max())])) + 1, dtype=np.int32)
    for i, lab in enumerate(labels):
        lut[lab] = i + 1
    idx = lut[label_map]
    colors = [BACKGROUND] + [class_color(i) for i in range(len(labels))]
    rgb = np.array([matplotlib.colors.to_rgb(c) for c in colors])[idx]
    h, w = label_map.shape
    fig, ax = plt.subplots(figsize=(7, 7 * h / max(w, 1) if w else 7))
    ax.imshow(rgb, interpolation="nearest")
    ax.set_title(title, fontsize=11)
    ax.axis("off")
    handles = [Patch(color=class_color(i), label=names.get(l, f"Class {l}")) for i, l in enumerate(labels)]
    ax.legend(handles=handles, loc="center left", bbox_to_anchor=(1.01, 0.5), fontsize=8, frameon=False)
    return _png(fig)


def error_map_png(err: np.ndarray, title: str) -> bytes:
    colors = np.array([matplotlib.colors.to_rgb(c) for c in [BACKGROUND, "#16A34A", "#DC2626"]])
    h, w = err.shape
    fig, ax = plt.subplots(figsize=(6, 6 * h / max(w, 1)))
    ax.imshow(colors[err], interpolation="nearest")
    ax.set_title(title, fontsize=11)
    ax.axis("off")
    ax.legend(handles=[Patch(color="#16A34A", label="Correct"), Patch(color="#DC2626", label="Wrong")],
              loc="lower center", bbox_to_anchor=(0.5, -0.08), ncol=2, fontsize=8, frameon=False)
    return _png(fig)


def confusion_png(cm: np.ndarray, labels: list[int], names: dict[int, str]) -> bytes:
    n = len(labels)
    with np.errstate(divide="ignore", invalid="ignore"):
        z = np.where(cm.sum(1, keepdims=True) > 0, cm / cm.sum(1, keepdims=True) * 100, 0)
    fig, ax = plt.subplots(figsize=(max(6, 0.5 * n + 3), max(5, 0.45 * n + 2.5)))
    ax.imshow(z, cmap="Blues", vmin=0, vmax=100)
    ticks = [names.get(l, f"Class {l}")[:22] for l in labels]
    ax.set_xticks(range(n), ticks, rotation=60, ha="right", fontsize=7)
    ax.set_yticks(range(n), ticks, fontsize=7)
    for i in range(n):
        for j in range(n):
            if z[i, j] >= 0.5:
                ax.text(j, i, f"{z[i, j]:.0f}", ha="center", va="center", fontsize=6,
                        color="white" if z[i, j] > 55 else "#111")
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    ax.set_title("Confusion matrix (row %)", fontsize=11)
    return _png(fig)


def compare_png(rows: list[dict]) -> bytes:
    models = [_short(r["Model"]) for r in rows]
    x = np.arange(len(models))
    fig, ax = plt.subplots(figsize=(8, 4))
    for k, (metric, color) in enumerate(zip(["OA (%)", "AA (%)", "Kappa"],
                                            [BRAND["primary"], BRAND["accent"], BRAND["green"]])):
        vals = [r[metric] * (100 if metric == "Kappa" else 1) for r in rows]
        ax.bar(x + (k - 1) * 0.27, vals, 0.27, label=metric if metric != "Kappa" else "Kappa x100",
               color=color)
    ax.set_xticks(x, models, rotation=15, fontsize=8)
    ax.set_ylim(0, 105)
    ax.legend(fontsize=8, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.15), frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    return _png(fig)
