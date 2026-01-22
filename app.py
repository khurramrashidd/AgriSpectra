import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import loadmat
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.decomposition import PCA
import seaborn as sns
import plotly.express as px
import pickle
import io

# --- SOFTWARE ENGINEERING: CONFIGURATION & PAGE SETUP ---
st.set_page_config(page_title="Hyperspectral Analysis Tool", layout="wide")

st.title("🛰️ Hyperspectral Image Analysis Dashboard")
st.markdown("""
This application performs classification on Hyperspectral Imaging (HSI) datasets (e.g., Indian Pines) 
using Machine Learning techniques.
""")

# --- FEATURE 1 (SE): MODULAR DATA LOADING WITH CACHING ---
# Software Engineering Technique: Caching expensive operations to optimize performance.
@st.cache_data
def load_data(img_file, gt_file):
    """
    Loads .mat files dynamically from user upload.
    """
    try:
        # Load Image
        data_img = loadmat(img_file)
        # Find the key that holds the data (ignoring private keys like __header__)
        key_img = [k for k in data_img.keys() if not k.startswith('_')][0]
        X = data_img[key_img]

        # Load Ground Truth
        data_gt = loadmat(gt_file)
        key_gt = [k for k in data_gt.keys() if not k.startswith('_')][0]
        y = data_gt[key_gt]
        
        return X, y
    except Exception as e:
        st.error(f"Error loading files: {e}")
        return None, None

# --- SIDEBAR: DATA UPLOAD ---
st.sidebar.header("1. Data Configuration")
uploaded_img = st.sidebar.file_uploader("Upload Hyperspectral Data (.mat)", type="mat")
uploaded_gt = st.sidebar.file_uploader("Upload Ground Truth (.mat)", type="mat")

if uploaded_img is not None and uploaded_gt is not None:
    X_data, y_data = load_data(uploaded_img, uploaded_gt)
    
    if X_data is not None:
        # --- ORIGINAL FEATURE: DATA SHAPES ---
        st.sidebar.success(f"Data Loaded: {X_data.shape}")
        st.sidebar.info(f"Ground Truth Loaded: {y_data.shape}")

        # --- FEATURE 2 (DS): INTERACTIVE SPECTRAL BAND VISUALIZATION ---
        # Data Science Technique: Exploratory Data Analysis (EDA) with interactivity.
        st.header("1. Exploratory Data Analysis")
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Spectral Band Visualization")
            # Slider to choose band
            band_idx = st.slider("Select Spectral Band to Visualize", 0, X_data.shape[2]-1, 100)
            fig, ax = plt.subplots(figsize=(6, 6))
            ax.imshow(X_data[:, :, band_idx], cmap="cubehelix")
            ax.set_title(f"Band {band_idx}")
            ax.axis('off')
            st.pyplot(fig)

        with col2:
            st.subheader("Ground Truth Labels")
            fig2, ax2 = plt.subplots(figsize=(6, 6))
            im = ax2.imshow(y_data, cmap="jet")
            plt.colorbar(im, ax=ax2)
            ax2.set_title("Ground Truth Map")
            ax2.axis('off')
            st.pyplot(fig2)

        # --- PREPROCESSING (Kept from original but optimized) ---
        height, width, bands = X_data.shape
        X_reshaped = X_data.reshape(-1, bands)
        y_reshaped = y_data.reshape(-1)

        # Filter background (Assuming 0 is background)
        # Note: Original code might verify this via EDA, usually 0 is background in Indian Pines
        valid_indices = y_reshaped > 0
        X_valid = X_reshaped[valid_indices]
        y_valid = y_reshaped[valid_indices]

        # --- FEATURE 3 (DS): DIMENSIONALITY REDUCTION (PCA) ---
        # Data Science Technique: Feature Extraction to reduce curse of dimensionality.
        st.sidebar.header("2. Preprocessing")
        use_pca = st.sidebar.checkbox("Apply PCA Dimensionality Reduction?")
        
        if use_pca:
            n_components = st.sidebar.slider("Number of Principal Components", 3, 50, 30)
            pca = PCA(n_components=n_components)
            with st.spinner(f"Applying PCA to reduce bands from {bands} to {n_components}..."):
                X_valid = pca.fit_transform(X_valid)
            st.sidebar.caption(f"Explained Variance: {np.sum(pca.explained_variance_ratio_):.2f}")

        # --- FEATURE 4 (SE): INTERACTIVE MODEL SELECTION & HYPERPARAMETERS ---
        # Software Engineering: Parameterizing logic for flexibility.
        st.sidebar.header("3. Model Training")
        model_type = st.sidebar.selectbox("Choose Model", ["k-Nearest Neighbors (kNN)", "Naive Bayes (GaussianNB)"])
        
        split_ratio = st.sidebar.slider("Train/Test Split Ratio", 0.1, 0.9, 0.8)
        
        model = None
        if model_type == "k-Nearest Neighbors (kNN)":
            k_value = st.sidebar.number_input("Neighbors (k)", min_value=1, max_value=20, value=5)
            model = KNeighborsClassifier(n_neighbors=k_value)
        else:
            model = GaussianNB()

        if st.sidebar.button("🚀 Train Model"):
            st.header("2. Model Evaluation Results")
            
            # Splitting Data
            X_train, X_test, y_train, y_test = train_test_split(X_valid, y_valid, test_size=1-split_ratio, random_state=42)
            
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Training
            status_text.text("Training Model...")
            model.fit(X_train, y_train)
            progress_bar.progress(50)
            
            # Prediction
            status_text.text("Predicting on Test Set...")
            y_pred = model.predict(X_test)
            progress_bar.progress(100)
            status_text.text("Done!")

            # Metrics
            acc = accuracy_score(y_test, y_pred)
            st.metric(label="Model Accuracy", value=f"{acc*100:.2f}%")

            # Detailed Report
            with st.expander("View Detailed Classification Report"):
                report = classification_report(y_test, y_pred, output_dict=True)
                st.dataframe(report)

            # Confusion Matrix Visualization
            st.subheader("Confusion Matrix")
            cm = confusion_matrix(y_test, y_pred)
            fig_cm = px.imshow(cm, text_auto=True, color_continuous_scale='Blues',
                               labels=dict(x="Predicted", y="Actual", color="Count"),
                               title="Confusion Matrix Heatmap")
            st.plotly_chart(fig_cm)

            # --- ORIGINAL FEATURE: VISUALIZE PREDICTION MAP ---
            st.subheader("Prediction Mapping")
            with st.spinner("Generating Full Classification Map... (This may take a moment)"):
                # We need to predict the whole image (excluding background ideally, or predict all)
                # If PCA was used, we must transform the whole image first
                if use_pca:
                    X_all_transformed = pca.transform(X_reshaped[valid_indices])
                    full_pred_valid = model.predict(X_all_transformed)
                else:
                    full_pred_valid = model.predict(X_reshaped[valid_indices])
                
                # Reconstruct image
                prediction_map = np.zeros(y_reshaped.shape)
                prediction_map[valid_indices] = full_pred_valid
                prediction_map = prediction_map.reshape(height, width)

                fig_pred, ax_pred = plt.subplots(figsize=(8, 8))
                ax_pred.imshow(prediction_map, cmap='jet')
                ax_pred.set_title(f"Predicted Classification Map ({model_type})")
                ax_pred.axis('off')
                st.pyplot(fig_pred)

            # --- FEATURE 5 (SE): MODEL DOWNLOAD ARTIFACT ---
            # Software Engineering Technique: Artifact Management / Deployment readiness.
            st.subheader("Export Model")
            buffer = io.BytesIO()
            pickle.dump(model, buffer)
            st.download_button(
                label="📥 Download Trained Model (.pkl)",
                data=buffer,
                file_name=f"{model_type.split()[0]}_hyperspectral_model.pkl",
                mime="application/octet-stream"
            )

else:
    st.info("Please upload both the Image Data file (.mat) and Ground Truth file (.mat) in the sidebar to begin.")
    st.markdown("### Example Dataset Links:")
    st.markdown("- [Indian_pines_gt.mat](https://drive.google.com/file/d/1-sz2um6EvOtZIu50Y_D5wyCEQqcFFfvZ/view?usp=sharing)")

    st.markdown("- [Indian_pines_corrected_DataFile_.mat](https://drive.google.com/file/d/137zF6UyIHY0C_8EyI-XsztRVAU7032ZK/view?usp=sharing)")
