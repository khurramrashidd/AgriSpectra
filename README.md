<p align="center">
  <img src="assets/logo.png" width="96" alt="AgriSpectra logo"/>
</p>

<h1 align="center">AgriSpectra</h1>
<p align="center"><b>Hyperspectral crop &amp; land-cover intelligence</b><br/>
by <a href="https://ibtidaatech.com">Ibtidaa Tech</a> — <i>From Beginning to Impact</i></p>

<p align="center">
  <img alt="SDG 2" src="https://img.shields.io/badge/SDG%202-Zero%20Hunger-DDA63A"/>
  <img alt="SDG 13" src="https://img.shields.io/badge/SDG%2013-Climate%20Action-3F7E44"/>
  <img alt="SDG 15" src="https://img.shields.io/badge/SDG%2015-Life%20on%20Land-56C02B"/>
  <img alt="SDG 9" src="https://img.shields.io/badge/SDG%209-Innovation-FD6925"/>
  <img alt="SDG 11" src="https://img.shields.io/badge/SDG%2011-Sustainable%20Cities-FD9D24"/>
  <img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-app-FF4B4B"/>
</p>

AgriSpectra turns hyperspectral images (100–200+ spectral bands) into crop maps, vegetation-health
indicators and land-cover statistics. It is a free, open Streamlit web app for students, researchers and
agri-planners, and the next version of the
Hyperspectral Image Analysis Dashboard (PCA + KNN/SVM, 69% on Indian Pines).

**Live app:** [agrispectra.streamlit.app](https://agrispectra.streamlit.app/)

![Spectral explorer](assets/screenshots/explore.png)

## ✨ Features

| Area | What you get |
|---|---|
| **Data** | Three bundled benchmark scenes (Indian Pines, Salinas Valley, Pavia University) — one click, no downloads. Upload your own `.mat` files too (MATLAB v5 and v7.3, image may be rows×cols×bands or bands×rows×cols). |
| **Spectral Explorer** | Any single band (with approximate wavelength), natural-colour and colour-infrared composites, NDVI map with vegetation-cover %, ground-truth map, mean spectral signature per class (±1 SD), pixel inspector. |
| **Train & Map** | kNN, Gaussian Naive Bayes, SVM (RBF), Random Forest and MLP neural network. Standardisation and PCA are fitted on training pixels only (no test leakage). Stratified split, training-size cap for speed, labelled-pixels or whole-scene map. |
| **Metrics** | Overall accuracy (OA), average accuracy (AA), Cohen's kappa, macro F1, per-class precision/recall/F1, confusion matrix, error map. Results stay on screen while you keep exploring. |
| **Compare Models** | Train several models on the *identical* split, ranked table, accuracy and time charts, side-by-side maps. |
| **Reports** | PDF report, HTML report (in the chosen language), metrics CSV, map PNG, trained pipeline `.pkl`. |
| **SDG Impact** | How the analysis serves SDG 2, 13, 15 (core) and 9, 11 (supporting); NDVI, vegetation cover and **area per class in hectares** from ground truth or your latest prediction map. |
| **Live weather & time** | Live clock and date for the user's location, current weather, 3-day forecast, crop water demand (FAO ET₀) and a simple field-work hint. Browser GPS with city-search fallback. Data from [Open-Meteo](https://open-meteo.com) (no API key). |
| **Languages** | English (default), हिन्दी and اردو (right-to-left layout). |

![Train & map](assets/screenshots/train.png)

## 🌍 SDG alignment

* **SDG 2 Zero Hunger** — crop-type maps and crop-area estimates feed yield forecasting, crop insurance and food-security planning.
* **SDG 13 Climate Action** — repeated vegetation / land-cover maps reveal drought stress and land change.
* **SDG 15 Life on Land** — separating woods, pasture, fallow and bare soil supports land-degradation monitoring.
* **SDG 9 Innovation** *(supporting)* — free, open tooling lowers the barrier to remote-sensing research.
* **SDG 11 Sustainable Cities** *(supporting)* — the urban Pavia scene maps roofs, asphalt, soil and green space.

## 🗂️ Project structure

```
AgriSpectra/
├── app.py                 # entry point: page config, navigation, sidebar, header/footer
├── views/                 # one file per page
│   ├── home.py  explore.py  train.py  compare.py  impact.py  about.py
├── core/                  # logic (no page code)
│   ├── datasets.py        # bundled scenes, .mat loading & validation, wavelengths
│   ├── models.py          # pipelines, split, training, metrics, maps, NDVI, areas
│   ├── viz.py             # Plotly figures + Matplotlib PNGs
│   ├── report.py          # PDF / HTML / CSV exports
│   ├── weather.py         # Open-Meteo forecast, geocoding, farm hints
│   ├── i18n.py            # English / Hindi / Urdu strings
│   ├── ui.py  controls.py # Streamlit helpers, sidebar, weather card
│   └── branding.py        # Ibtidaa Tech colours, CSS, logo
├── data/                  # bundled .mat scenes (~66 MB)
├── assets/                # logo, README screenshots
├── tests/                 # pytest: core logic + full UI tests (AppTest)
├── .streamlit/config.toml # theme and server settings
├── requirements.txt       # runtime dependencies
└── requirements-dev.txt   # + pytest
```

## 🏃 Run locally (Windows, VS Code terminal)

```bat
cd AgriSpectra
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
streamlit run app.py
```

macOS / Linux: use `source .venv/bin/activate` instead of the `activate` line.

Run the tests (about 1 minute):

```bat
python -m pytest -q
```

## 🚀 Deploy on Streamlit Community Cloud

1. Push this folder to a new GitHub repository (for example `AgriSpectra`).
2. Go to <https://share.streamlit.io> → **Create app** → **Deploy a public app from GitHub**.
3. Repository: your new repo · Branch: `main` · Main file path: `app.py`.
4. **App URL**: type `agrispectra` (if taken, try `agrispectra-ibtidaa`).
5. **Advanced settings** → Python version **3.12** → Deploy.

No secrets or API keys are needed. The previous app keeps running from its own repository.

## ✅ Tested versions

The full test suite (41 tests: every page in every language, every model, every dataset, uploads, reports)
passes on Python 3.12 and 3.13 with both the **newest** versions allowed by `requirements.txt`
(Streamlit 1.68, scikit-learn 1.9, NumPy 2.5, pandas 3.1, Plotly 7.2) and the **oldest**
(Streamlit 1.44, scikit-learn 1.5, NumPy 2.0, pandas 2.2.2, Plotly 5.22).

## 📚 Data credits

Sample scenes are public hyperspectral benchmark datasets distributed by the Computational Intelligence
Group (GIC), University of the Basque Country:

* **Indian Pines** — AVIRIS, north-western Indiana (USA), 1992, 145×145 px, 200 bands, 16 classes. Ground truth by Purdue University.
* **Salinas Valley** — AVIRIS, California (USA), 512×217 px, 204 bands, 16 classes.
* **Pavia University** — ROSIS, Pavia (Italy), 610×340 px, 103 bands, 9 classes. Courtesy of Prof. Paolo Gamba, University of Pavia.

Band wavelengths shown in the app are approximate band centres.

## 🔒 Privacy

Uploaded files are processed in memory for the current session only and are not stored. If a user allows
location access, the coordinates are sent only to Open-Meteo (weather) and BigDataCloud (place name).

## 🏢 About

Built by **Khurram Rashid** under **Ibtidaa Tech**, an MSME (Udyam) registered startup.
Contact: [ibtidaatech@gmail.com](mailto:ibtidaatech@gmail.com) · [ibtidaatech.com](https://ibtidaatech.com)

## Licence

© 2026 Ibtidaa Tech. All rights reserved. The code is here to read. To use, copy or change it, ask ibtidaatech@gmail.com
first. Parts made by others keep their own licences. See [LICENSE](LICENSE).
