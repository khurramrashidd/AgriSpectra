# 🛰️ Hyperspectral Image Analysis Dashboard

A **Streamlit-based Web Application** for analyzing and classifying Hyperspectral Imaging (HSI) datasets. This tool applies machine learning techniques to identify land cover types from high-dimensional spectral data (e.g., Indian Pines dataset).

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)

## 📖 Overview

This project refactors a traditional Python script into a modular, interactive **Software Engineering** product. It allows users to upload raw `.mat` hyperspectral files, visualize spectral bands interactively, apply **Data Science** preprocessing techniques (like PCA), train models, and export results—all via a user-friendly web interface.

## 🚀 Key Features

### 🛠️ Software Engineering Enhancements
1.  **Interactive Dashboard**: Built with Streamlit for real-time interaction.
2.  **Optimized Performance**: Uses `@st.cache_data` to handle heavy `.mat` file loading efficiently.
3.  **Modular Design**: Clean separation of data loading, processing, and visualization logic.
4.  **Model Persistence**: Save and download your trained models (`.pkl` format) for deployment.
5.  **Dynamic Configuration**: Adjust hyperparameters (k-Neighbors, Split Ratio) via the UI without touching code.

### 📊 Data Science Capabilities
1.  **Exploratory Data Analysis (EDA)**: Interactive sliders to visualize any of the 200+ spectral bands and Ground Truth maps.
2.  **Dimensionality Reduction**: Optional **Principal Component Analysis (PCA)** implementation to reduce feature space and improve speed.
3.  **Model Comparison**: Switch between **k-Nearest Neighbors (kNN)** and **Gaussian Naive Bayes**.
4.  **Advanced Metrics**: Real-time confusion matrix heatmaps and classification reports.
5.  **Full Map Visualization**: Reconstructs and paints the predicted class labels back onto the original spatial grid.

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/hyperspectral-dashboard.git](https://github.com/your-username/hyperspectral-dashboard.git)
    cd hyperspectral-dashboard
    ```

2.  **Install dependencies:**
    ```bash
    pip install streamlit numpy matplotlib scipy scikit-learn plotly seaborn
    ```

## 🏃‍♂️ Usage

1.  **Run the Streamlit app:**
    ```bash
    streamlit run app.py
    ```

2.  **Upload Data:**
    * Open the sidebar in the browser window.
    * Upload your Hyperspectral Image file (`.mat`).
    * Upload your Ground Truth file (`.mat`).

3.  **Configure & Train:**
    * Visualize bands in the "Exploratory Data Analysis" section.
    * (Optional) Enable PCA in the sidebar to speed up training.
    * Select your model (kNN or Naive Bayes) and tune parameters.
    * Click **🚀 Train Model**.

## 📂 Dataset

This application is designed to work with `.mat` (Matlab) format hyperspectral data. The default testing was performed on the **Indian Pines** dataset.

**Download the Sample Data:**
* [Indian_pines_corrected.mat](https://drive.google.com/file/d/137zF6UyIHY0C_8EyI-XsztRVAU7032ZK/view?usp=sharing) (Image Data)
* [Indian_pines_gt.mat](https://drive.google.com/file/d/1-sz2um6EvOtZIu50Y_D5wyCEQqcFFfvZ/view?usp=sharing) (Ground Truth Labels)

## 📸 Screenshots

*(Optional: Add screenshots of your dashboard here after running it)*

## 🤝 Contributing

Contributions are welcome! Please fork this repository and submit a pull request for any features, bug fixes, or documentation improvements.

---
*Developed as part of a Software Engineering & Data Science initiative.*