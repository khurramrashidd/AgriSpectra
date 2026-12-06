"""Downloadable reports: PDF (English), HTML (any UI language) and CSV."""
from __future__ import annotations

import base64
import html
import io
from datetime import datetime, timezone
from typing import Optional

import pandas as pd
from fpdf import FPDF

from . import viz
from .branding import APP_NAME, APP_VERSION, BRAND, COMPANY, COMPANY_EMAIL, COMPANY_SITE, COMPANY_TAGLINE
from .datasets import Scene
from .i18n import RTL_LANGUAGES, translate
from .models import MODEL_NAMES, RunResult, error_map

_REPLACE = {"—": "-", "–": "-", "’": "'", "‘": "'", "“": '"', "”": '"', "…": "...", "≈": "~",
            "₀": "0", "→": "->", "•": "-", "×": "x"}


def _l1(text) -> str:
    s = str(text)
    for a, b in _REPLACE.items():
        s = s.replace(a, b)
    return s.encode("latin-1", "replace").decode("latin-1")


def _hex(c: str) -> tuple[int, int, int]:
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def scene_facts(scene: Scene) -> list[tuple[str, str]]:
    facts = [("Dataset", scene.name),
             ("Size", f"{scene.height} x {scene.width} pixels, {scene.bands} bands"),
             ("Classes", str(scene.n_classes)), ("Labelled pixels", f"{scene.n_labeled:,}")]
    if scene.info:
        facts += [("Sensor", scene.info.sensor), ("Location", scene.info.location),
                  ("Year", scene.info.year), ("Pixel size", f"{scene.info.gsd_m} m"),
                  ("Spectral range", scene.info.spectral_range)]
    return facts


def settings_facts(r: RunResult) -> list[tuple[str, str]]:
    params = ", ".join(f"{k}={v}" for k, v in r.params.items()) or "defaults"
    rows = [("Model", r.model_name), ("Parameters", params),
            ("Standardised", "yes" if r.prep.standardize else "no"),
            ("PCA", f"{r.prep.pca_components} components" if r.prep.pca_components else "off"),
            ("Training share", f"{r.prep.train_frac:.0%} of labelled pixels (max {r.prep.max_train:,})"),
            ("Train / test pixels", f"{r.n_train:,} / {r.n_test:,}"),
            ("Stratified split", "yes" if r.stratified else "no"), ("Random seed", str(r.prep.seed))]
    if r.explained_variance is not None:
        rows.append(("PCA variance kept", f"{r.explained_variance * 100:.1f}%"))
    return rows


# ---------------------------------------------------------------- PDF
class _PDF(FPDF):
    def header(self):
        r, g, b = _hex(BRAND["primary"])
        self.set_fill_color(r, g, b)
        self.rect(0, 0, self.w, 18, "F")
        self.set_text_color(255, 255, 255)
        self.set_font("Helvetica", "B", 13)
        self.set_xy(10, 4)
        self.cell(0, 6, _l1(f"{APP_NAME}  |  Hyperspectral Analysis Report"))
        self.set_font("Helvetica", "", 8)
        self.set_xy(10, 10)
        self.cell(0, 5, _l1(f"{COMPANY} - {COMPANY_TAGLINE}"))
        self.set_text_color(20, 35, 31)
        self.set_y(24)

    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica", "", 7.5)
        self.set_text_color(91, 107, 122)
        self.cell(0, 5, _l1(f"{APP_NAME} v{APP_VERSION} by {COMPANY} | {COMPANY_SITE} | {COMPANY_EMAIL}"
                            f" | Page {self.page_no()}"), align="C")


def _section(pdf: _PDF, title: str):
    pdf.ln(2)
    r, g, b = _hex(BRAND["primary"])
    pdf.set_text_color(r, g, b)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 7, _l1(title), new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(20, 35, 31)
    pdf.set_font("Helvetica", "", 9.5)


def _kv(pdf: _PDF, rows: list[tuple[str, str]]):
    pdf.set_font("Helvetica", "", 9)
    with pdf.table(col_widths=(45, 135), text_align="LEFT", line_height=5.5,
                   first_row_as_headings=False) as table:
        for k, v in rows:
            row = table.row()
            row.cell(_l1(k))
            row.cell(_l1(v))


def _df_table(pdf: _PDF, df: pd.DataFrame, font: float = 8):
    pdf.set_font("Helvetica", "", font)
    with pdf.table(text_align="LEFT", line_height=4.8) as table:
        head = table.row()
        for c in df.columns:
            head.cell(_l1(c))
        for _, rec in df.iterrows():
            row = table.row()
            for v in rec.values:
                row.cell(_l1(f"{v:,}" if isinstance(v, int) else v))


def _image(pdf: _PDF, png: bytes, w: float):
    from PIL import Image  # Pillow ships with Matplotlib
    iw, ih = Image.open(io.BytesIO(png)).size
    max_h = pdf.h - 55  # page minus header, footer and one section heading
    h = w * ih / iw
    if h > max_h:  # very tall image: shrink to fit one page
        w, h = w * max_h / h, max_h
    if pdf.get_y() + h > pdf.h - 16:
        pdf.add_page()
    x = (pdf.w - w) / 2
    pdf.image(io.BytesIO(png), x=x, w=w)
    pdf.ln(3)


def _titled_image(pdf: _PDF, title: str, png: bytes, w: float):
    """Section heading + image, moved to a new page together so the heading is never orphaned."""
    from PIL import Image
    iw, ih = Image.open(io.BytesIO(png)).size
    h = min(w * ih / iw, pdf.h - 55)
    if pdf.get_y() + 12 + h > pdf.h - 16:
        pdf.add_page()
    _section(pdf, title)
    _image(pdf, png, w)


def _sdg_note(pdf: _PDF, scene: Scene):
    _section(pdf, "SDG relevance")
    goals = scene.info.sdgs if scene.info else (2, 13, 15)
    text = {
        2: "SDG 2 Zero Hunger - crop-type maps and area estimates support yield forecasting and food-security planning.",
        9: "SDG 9 Innovation - an open, free tool widens access to remote-sensing analysis.",
        11: "SDG 11 Sustainable Cities - urban surface maps support greener, cooler city planning.",
        13: "SDG 13 Climate Action - repeated land-cover maps help monitor drought stress and land change.",
        15: "SDG 15 Life on Land - separating vegetation, soil and fallow helps track land degradation.",
    }
    for g in goals:
        pdf.multi_cell(0, 5, _l1("- " + text.get(g, f"SDG {g}")), new_x="LMARGIN", new_y="NEXT")


def build_pdf(scene: Scene, r: RunResult) -> bytes:
    pdf = _PDF(format="A4")
    pdf.set_auto_page_break(True, margin=16)
    pdf.add_page()
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, _l1(f"Generated {_now()}"), new_x="LMARGIN", new_y="NEXT")

    _section(pdf, "1. Dataset")
    _kv(pdf, scene_facts(scene))
    _section(pdf, "2. Model and settings")
    _kv(pdf, settings_facts(r))
    _section(pdf, "3. Accuracy")
    _kv(pdf, [("Overall accuracy (OA)", f"{r.oa * 100:.2f}%"),
              ("Average accuracy (AA)", f"{r.aa * 100:.2f}%"),
              ("Cohen's kappa", f"{r.kappa:.4f}"), ("Macro F1", f"{r.f1_macro:.4f}"),
              ("Training time", f"{r.train_seconds:.2f} s"),
              ("Prediction time (test set)", f"{r.predict_seconds:.2f} s")])
    pdf.set_font("Helvetica", "I", 8)
    pdf.multi_cell(0, 4.5, _l1("Note: pixels were split at random, so spatially neighbouring pixels can "
                               "appear in both training and test sets; accuracy on unseen fields is "
                               "usually lower."), new_x="LMARGIN", new_y="NEXT")

    pdf.add_page()
    _section(pdf, "4. Per-class scores")
    _df_table(pdf, pd.DataFrame(r.per_class).drop(columns=["Label"]))

    _titled_image(pdf, "5. Confusion matrix", viz.confusion_png(r.cm, r.labels, r.class_names), w=122)
    if r.pred_map is not None:
        _titled_image(pdf, "6. Prediction map",
                      viz.label_map_png(r.pred_map, r.labels, r.class_names,
                                        f"{r.model_name} ({r.map_scope} pixels)"), w=165)
    _titled_image(pdf, "7. Errors on test pixels",
                  viz.error_map_png(error_map(scene, r), "Test pixels: correct vs wrong"), w=110)
    _sdg_note(pdf, scene)
    return bytes(pdf.output())


def build_compare_pdf(scene: Scene, results: list[RunResult]) -> bytes:
    pdf = _PDF(format="A4")
    pdf.set_auto_page_break(True, margin=16)
    pdf.add_page()
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, _l1(f"Model comparison - generated {_now()}"), new_x="LMARGIN", new_y="NEXT")
    _section(pdf, "1. Dataset")
    _kv(pdf, scene_facts(scene))
    p = results[0].prep
    _section(pdf, "2. Shared settings")
    _kv(pdf, [("Training share", f"{p.train_frac:.0%} (max {p.max_train:,} pixels)"),
              ("Standardised", "yes" if p.standardize else "no"),
              ("PCA", f"{p.pca_components} components" if p.pca_components else "off"),
              ("Random seed", str(p.seed))])
    _section(pdf, "3. Results")
    rows = sorted((r.summary_row() for r in results), key=lambda d: -d["OA (%)"])
    _df_table(pdf, pd.DataFrame(rows).drop(columns=["Train px", "Test px"]), font=8)
    _image(pdf, viz.compare_png(rows), w=170)
    for r in results:
        if r.pred_map is not None:
            _titled_image(pdf, f"Map - {r.model_name}",
                          viz.label_map_png(r.pred_map, r.labels, r.class_names, r.model_name), w=140)
    _sdg_note(pdf, scene)
    return bytes(pdf.output())


# ---------------------------------------------------------------- CSV
def metrics_csv(r: RunResult) -> bytes:
    summary = pd.DataFrame([r.summary_row()])
    per_class = pd.DataFrame(r.per_class)
    buf = io.StringIO()
    buf.write("# Summary\n")
    summary.to_csv(buf, index=False)
    buf.write("\n# Per-class\n")
    per_class.to_csv(buf, index=False)
    return buf.getvalue().encode("utf-8-sig")


def compare_csv(results: list[RunResult]) -> bytes:
    df = pd.DataFrame([r.summary_row() for r in results]).sort_values("OA (%)", ascending=False)
    return df.to_csv(index=False).encode("utf-8-sig")


# ---------------------------------------------------------------- HTML
def _img_tag(png: bytes, alt: str) -> str:
    return (f'<img alt="{html.escape(alt)}" style="max-width:100%;height:auto" '
            f'src="data:image/png;base64,{base64.b64encode(png).decode()}"/>')


def _table(rows: list[tuple[str, str]]) -> str:
    body = "".join(f"<tr><th>{html.escape(str(k))}</th><td>{html.escape(str(v))}</td></tr>" for k, v in rows)
    return f"<table>{body}</table>"


def _html_doc(title: str, body: str, lang: str) -> bytes:
    rtl = lang in RTL_LANGUAGES
    b = BRAND
    doc = f"""<!DOCTYPE html><html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title>
<style>
body{{font-family:'Segoe UI','Noto Sans','Noto Sans Devanagari','Noto Nastaliq Urdu',sans-serif;margin:0;background:{b['bg']};color:{b['ink']}}}
header{{background:{b['primary']};color:#fff;padding:18px 28px}} header h1{{margin:0;font-size:22px}} header p{{margin:4px 0 0;opacity:.85}}
main{{max-width:980px;margin:0 auto;padding:20px 24px}} h2{{color:{b['primary']};border-bottom:2px solid {b['accent']};padding-bottom:4px}}
table{{border-collapse:collapse;width:100%;background:#fff;margin:8px 0 16px}} th,td{{border:1px solid {b['border']};padding:6px 10px;text-align:start;font-size:14px}}
th{{background:#eef3fa;width:32%}} .df th{{width:auto}} .note{{color:{b['muted']};font-size:13px}}
footer{{text-align:center;color:{b['muted']};font-size:13px;padding:20px}}
</style></head><body>
<header><h1>{html.escape(title)}</h1><p>{APP_NAME} · {COMPANY} — {COMPANY_TAGLINE} · {_now()}</p></header>
<main>{body}</main>
<footer>{APP_NAME} v{APP_VERSION} · <a href="{COMPANY_SITE}">{COMPANY}</a> · {COMPANY_EMAIL}</footer>
</body></html>"""
    return doc.encode("utf-8")


def build_html(scene: Scene, r: RunResult, lang: str = "en") -> bytes:
    t = lambda k, **kw: translate(k, lang, **kw)  # noqa: E731
    per_class = pd.DataFrame(r.per_class).drop(columns=["Label"])
    parts = [
        f"<h2>{t('current_dataset')}</h2>", _table(scene_facts(scene)),
        f"<h2>{t('model')}</h2>", _table(settings_facts(r)),
        f"<h2>{t('results_title')}</h2>",
        _table([(t("oa"), f"{r.oa * 100:.2f}%"), (t("aa"), f"{r.aa * 100:.2f}%"),
                (t("kappa"), f"{r.kappa:.4f}"), (t("f1"), f"{r.f1_macro:.4f}"),
                (t("train_time"), f"{r.train_seconds:.2f} s")]),
        f'<p class="note">{html.escape(t("random_split_note"))}</p>',
        f"<h2>{t('tab_classes')}</h2>", per_class.to_html(index=False, classes="df", border=0),
        f"<h2>{t('tab_cm')}</h2>", _img_tag(viz.confusion_png(r.cm, r.labels, r.class_names), "confusion"),
    ]
    if r.pred_map is not None:
        parts += [f"<h2>{t('map_pred')}</h2>",
                  _img_tag(viz.label_map_png(r.pred_map, r.labels, r.class_names, r.model_name), "map")]
    parts += [f"<h2>{t('map_err')}</h2>",
              _img_tag(viz.error_map_png(error_map(scene, r), "Test pixels"), "errors")]
    return _html_doc(f"{APP_NAME} — {r.model_name} — {scene.name}", "\n".join(parts), lang)


def build_compare_html(scene: Scene, results: list[RunResult], lang: str = "en") -> bytes:
    t = lambda k, **kw: translate(k, lang, **kw)  # noqa: E731
    rows = sorted((r.summary_row() for r in results), key=lambda d: -d["OA (%)"])
    parts = [f"<h2>{t('current_dataset')}</h2>", _table(scene_facts(scene)),
             f"<h2>{t('compare_title')}</h2>",
             pd.DataFrame(rows).to_html(index=False, classes="df", border=0),
             _img_tag(viz.compare_png(rows), "comparison")]
    for r in results:
        if r.pred_map is not None:
            parts += [f"<h3>{html.escape(r.model_name)}</h3>",
                      _img_tag(viz.label_map_png(r.pred_map, r.labels, r.class_names, r.model_name), r.model_name)]
    return _html_doc(f"{APP_NAME} — {t('compare_title')} — {scene.name}", "\n".join(parts), lang)


def map_png(r: RunResult) -> Optional[bytes]:
    if r.pred_map is None:
        return None
    return viz.label_map_png(r.pred_map, r.labels, r.class_names, f"{MODEL_NAMES[r.model_key]}")
