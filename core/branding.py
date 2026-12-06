"""Ibtidaa Tech brand constants, SDG colours and page CSS."""
from __future__ import annotations

APP_VERSION = "1.0.0"
APP_NAME = "AgriSpectra"
COMPANY = "Ibtidaa Tech"
COMPANY_TAGLINE = "From Beginning to Impact"
COMPANY_EMAIL = "ibtidaatech@gmail.com"
COMPANY_SITE = "https://ibtidaatech.com"
DEVELOPER = "Khurram Rashid"
PREVIOUS_APP_URL = "https://hyperspectral-image-analysis-dashboard.streamlit.app/"

BRAND = {
    "primary": "#0F4784",   # Ibtidaa navy (from the company logo)
    "primary_dark": "#0A3361",
    "accent": "#F2A93B",    # Ibtidaa amber
    "green": "#2E8B57",     # agri accent
    "bg": "#F6F8FC",        # ibtidaatech.com theme colour
    "card": "#FFFFFF",
    "ink": "#14231F",
    "muted": "#5B6B7A",
    "border": "#E3E8F0",
}

# Official UN SDG colours - used only as accents.
SDG = {
    2: {"color": "#DDA63A", "key": "sdg2"},
    9: {"color": "#FD6925", "key": "sdg9"},
    11: {"color": "#FD9D24", "key": "sdg11"},
    13: {"color": "#3F7E44", "key": "sdg13"},
    15: {"color": "#56C02B", "key": "sdg15"},
}
CORE_SDGS = (2, 13, 15)
SUPPORTING_SDGS = (9, 11)
SDG_URL = "https://sdgs.un.org/goals/goal{n}"


def css(rtl: bool = False) -> str:
    b = BRAND
    rtl_css = """
    [data-testid="stMain"] .stMarkdown, [data-testid="stMain"] h1, [data-testid="stMain"] h2,
    [data-testid="stMain"] h3, [data-testid="stMain"] p, [data-testid="stMain"] li,
    [data-testid="stMain"] [data-testid="stCaptionContainer"], [data-testid="stSidebar"] .stMarkdown,
    [data-testid="stWidgetLabel"], .as-card, .as-hero, .as-footer {
        direction: rtl; text-align: right;
        font-family: 'Noto Nastaliq Urdu', 'Noto Naskh Arabic', 'Jameel Noori Nastaleeq', serif;
        line-height: 2.0;
    }
    """ if rtl else ""
    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@400;600&family=Noto+Sans+Devanagari:wght@400;600&display=swap');
:root {{ --as-primary:{b['primary']}; --as-accent:{b['accent']}; --as-ink:{b['ink']}; }}
.block-container {{ padding-top: 3.2rem; padding-bottom: 1rem; max-width: 1250px; }}
html, body, [class*="css"] {{ font-family: 'Inter', 'Segoe UI', 'Noto Sans Devanagari', sans-serif; }}
.as-header {{
    display:flex; align-items:center; gap:14px; padding:14px 20px; margin-bottom:14px;
    background: linear-gradient(110deg, {b['primary']} 0%, {b['primary_dark']} 70%, #123f2c 100%);
    border-radius:16px; color:#fff; box-shadow:0 6px 20px rgba(15,71,132,.18);
}}
.as-header .t1 {{ font-size:1.45rem; font-weight:700; letter-spacing:.2px; line-height:1.2; }}
.as-header .t2 {{ font-size:.88rem; opacity:.9; }}
.as-header .pill {{
    margin-left:auto; background:{b['accent']}; color:#1b1300; font-weight:600; font-size:.78rem;
    padding:5px 12px; border-radius:999px; white-space:nowrap;
}}
.as-spectrum {{ height:4px; border-radius:4px; margin:-8px 0 16px 0;
    background:linear-gradient(90deg,#6a00ff,#0066ff,#00b3b3,#2ecc40,#ffdc00,#ff851b,#ff4136,#85144b); }}
.as-card {{
    background:{b['card']}; border:1px solid {b['border']}; border-radius:14px; padding:16px 18px;
    box-shadow:0 1px 3px rgba(16,24,40,.05); height:100%;
}}
.as-card h4 {{ margin:0 0 6px 0; color:{b['primary']}; font-size:1.02rem; }}
.as-card p {{ margin:0; color:{b['muted']}; font-size:.92rem; }}
.as-hero {{
    background: radial-gradient(1200px 300px at 0% 0%, #e8f1fb 0%, {b['bg']} 60%);
    border:1px solid {b['border']}; border-radius:18px; padding:26px 28px; margin-bottom:10px;
}}
.as-hero h1 {{ color:{b['primary']}; font-size:1.9rem; line-height:1.25; margin:0 0 10px 0; }}
.as-hero p {{ color:{b['ink']}; font-size:1.02rem; margin:0; }}
.as-sdg {{
    display:inline-flex; align-items:center; gap:8px; padding:6px 12px 6px 6px; margin:3px 6px 3px 0;
    border-radius:999px; background:#fff; border:1px solid {b['border']}; font-size:.86rem;
    color:{b['ink']}; text-decoration:none;
}}
.as-sdg b {{ color:#fff; border-radius:999px; padding:2px 9px; font-size:.8rem; }}
.as-sdg-card {{ border-left:6px solid var(--c); }}
.as-footer {{
    margin-top:28px; padding:14px 4px 4px 4px; border-top:1px solid {b['border']};
    color:{b['muted']}; font-size:.84rem; text-align:center;
}}
.as-footer a {{ color:{b['primary']}; text-decoration:none; }}
div[data-testid="stMetric"] {{
    background:#fff; border:1px solid {b['border']}; border-radius:12px; padding:10px 14px;
}}
[data-testid="stMetricValue"], [data-testid="stMetricValue"] * {{
    color:{b['primary']}; font-size:1.45rem !important; overflow:visible !important; text-overflow:clip !important; }}
div[data-testid="stMetricLabel"] p {{ font-size:.82rem; }}
{rtl_css}
</style>
"""


LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <defs>
    <linearGradient id="spec" x1="0" x2="1" y1="0" y2="0">
      <stop offset="0" stop-color="#6a00ff"/><stop offset=".2" stop-color="#0066ff"/>
      <stop offset=".4" stop-color="#00b3b3"/><stop offset=".6" stop-color="#2ecc40"/>
      <stop offset=".8" stop-color="#ffdc00"/><stop offset="1" stop-color="#ff4136"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="60" height="60" rx="14" fill="#0F4784"/>
  <path d="M32 50 C18 44 16 28 26 17 C30 13 38 11 46 12 C48 24 45 38 32 50 Z" fill="#3CB371"/>
  <path d="M32 50 C33 38 37 27 44 16" stroke="#0F4784" stroke-width="2.2" fill="none" stroke-linecap="round"/>
  <rect x="12" y="53" width="40" height="4" rx="2" fill="url(#spec)"/>
  <circle cx="47" cy="47" r="5" fill="#F2A93B"/>
</svg>"""
