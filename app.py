import streamlit as st
import tensorflow as tf
import numpy as np
import pandas as pd
from tensorflow.keras.applications.efficientnet import preprocess_input
from PIL import Image
import os

from model_utils import load_model_with_quantization
from disease_info import disease_data
from fertilizer_info import get_fertilizer_info
from weather_alert import get_weather_data, predict_disease_risk
from translator import translate_text, language_map
from chatbot import get_chatbot_response

# --- Page Configuration ---
st.set_page_config(
    page_title="AI Plant Disease Detection",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- Custom CSS for Styling ---
st.markdown("""
<style>
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }

    body, .stApp {
        background: #f5f5f5;
        color: #111;
    }

    /* Hide the sidebar completely */
    [data-testid="stSidebar"] {
        display: none !important;
    }

    /* Simple top navigation styling */
    .navbar {
        background: #ffffff;
        padding: 12px 20px;
        margin-bottom: 18px;
        border-bottom: 1px solid #ddd;
        position: sticky;
        top: 0;
        z-index: 1000;
    }

    .navbar-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        max-width: 100%;
    }

    .navbar-brand {
        display: flex;
        align-items: center;
        gap: 10px;
        font-size: 22px;
        font-weight: 700;
        color: #111;
        text-decoration: none;
    }

    .navbar-brand-text {
        font-size: 16px;
        font-weight: 700;
        color: #111;
    }

    .navbar-brand-subtitle {
        font-size: 11px;
        color: #666;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }

    .navbar-nav {
        display: flex;
        gap: 10px;
        align-items: center;
    }

    .nav-link {
        padding: 8px 14px;
        color: #333;
        text-decoration: none;
        border-radius: 8px;
        font-size: 13px;
        font-weight: 600;
        border: 1px solid transparent;
        transition: background 0.2s ease, color 0.2s ease;
    }

    .nav-link:hover,
    .nav-link.active {
        background-color: #e8f5e9;
        color: #1b5e20;
        border-color: #c8e6c9;
    }

    .navbar-end {
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .language-selector {
        background-color: #ffffff;
        border: 1px solid #ccc;
        color: #333;
        padding: 6px 10px;
        border-radius: 8px;
        font-size: 12px;
        font-weight: 600;
    }

    .main-content {
        padding: 12px 18px 24px;
        min-height: calc(100vh - 60px);
    }

    .dashboard-card,
    .prediction-card,
    .alt-predictions,
    .info-card,
    .metric-card,
    .chat-bubble {
        background: #ffffff;
        border-radius: 12px;
        box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08);
    }

    .dashboard-card {
        padding: 20px;
        border: 1px solid #e3e3e3;
        margin-bottom: 18px;
    }

    .dashboard-card-title {
        font-size: 13px;
        font-weight: 700;
        color: #444;
        letter-spacing: 0.5px;
        margin-bottom: 10px;
    }

    .dashboard-card-value {
        font-size: 30px;
        font-weight: 700;
        color: #2e7d32;
        margin-bottom: 6px;
    }

    .prediction-card {
        padding: 24px;
        border: 1px solid #e3e3e3;
        margin: 18px 0;
    }

    .prediction-label,
    .metric-label {
        font-size: 12px;
        font-weight: 700;
        color: #666;
        text-transform: uppercase;
        letter-spacing: 0.4px;
        margin-bottom: 8px;
    }

    .prediction-disease,
    .metric-value {
        font-size: 28px;
        font-weight: 700;
        color: #2e7d32;
    }

    .prediction-confidence {
        font-size: 14px;
        color: #555;
    }

    .confidence-container {
        margin: 18px 0;
    }

    .confidence-label {
        display: flex;
        justify-content: space-between;
        font-size: 13px;
        font-weight: 600;
        color: #333;
        margin-bottom: 8px;
    }

    .confidence-bar {
        width: 100%;
        height: 8px;
        background-color: #ededed;
        border-radius: 4px;
        overflow: hidden;
    }

    .confidence-fill {
        height: 100%;
        background: #2e7d32;
        border-radius: 4px;
        transition: width 0.4s ease;
    }

    .alt-predictions {
        padding: 18px;
        border: 1px solid #e3e3e3;
        margin: 18px 0;
    }

    .prediction-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 12px;
        background: #fafafa;
        border-radius: 10px;
        margin-bottom: 10px;
        border: 1px solid #ececec;
    }

    .prediction-name {
        font-weight: 600;
        color: #333;
    }

    .prediction-score {
        font-weight: 700;
        color: #2e7d32;
    }

    .info-card {
        padding: 18px;
        border: 1px solid #e3e3e3;
        margin: 14px 0;
    }

    .info-card-title {
        font-size: 13px;
        font-weight: 700;
        color: #2e7d32;
        letter-spacing: 0.4px;
        margin-bottom: 10px;
    }

    .info-card-content {
        font-size: 14px;
        line-height: 1.6;
        color: #555;
    }

    .metric-card {
        padding: 18px;
        border: 1px solid #e3e3e3;
        margin-bottom: 16px;
    }

    .chat-bubble {
        padding: 14px 18px;
        margin-bottom: 12px;
        max-width: 80%;
        font-size: 14px;
        line-height: 1.5;
    }

    .user-msg {
        background-color: #2e7d32;
        color: #ffffff;
        margin-left: auto;
        border-bottom-right-radius: 6px;
    }

    .bot-msg {
        background-color: #e8f5e9;
        color: #1b5e20;
        margin-right: auto;
        border-bottom-left-radius: 6px;
    }

    .stButton > button {
        background: #2e7d32;
        color: #ffffff;
        border: none;
        border-radius: 8px;
        font-weight: 700;
        padding: 10px 18px;
        transition: background 0.2s ease;
    }

    .stButton > button:hover {
        background: #27632b;
    }

    .upload-zone {
        background: #ffffff;
        border: 1px dashed #bbb;
        border-radius: 12px;
        padding: 30px 18px;
        text-align: center;
        color: #333;
    }

    .upload-icon {
        font-size: 42px;
        margin-bottom: 10px;
    }

    .upload-text {
        font-size: 15px;
        font-weight: 600;
        color: #333;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        border-bottom: 1px solid #ddd;
    }

    .stTabs [aria-selected="true"] {
        border-bottom: 2px solid #2e7d32 !important;
        color: #2e7d32 !important;
    }

    @media (max-width: 768px) {
        .navbar-container {
            flex-direction: column;
            align-items: flex-start;
            gap: 10px;
        }
        
        .dashboard-card,
        .prediction-card,
        .info-card,
        .metric-card,
        .alt-predictions {
            padding: 16px;
        }
        
        .prediction-disease,
        .metric-value {
            font-size: 24px;
        }
    }
</style>
""", unsafe_allow_html=True)

# --- Load Model (Cached) ---
from model_utils import load_model_with_quantization

@st.cache_resource
def load_disease_model():
    model_path = "./final_plant_disease_model.keras/"
    if os.path.exists(model_path):
        return load_model_with_quantization(model_path, compile=False)
    else:
        st.error(f"Model not found at {model_path}. Please ensure it exists.")
        return None

@st.cache_data
def get_cached_disease_info(disease, language):
    """Cache disease info and translations to avoid redundant API calls."""
    info = disease_data.get(disease, None)
    fert_info = get_fertilizer_info(disease)
    
    if info:
        info = {
            'description': translate_text(info['description'], language),
            'prevention': translate_text(info['prevention'], language),
            'organic': translate_text(info['organic'], language),
            'chemical': translate_text(info['chemical'], language),
        }
    
    if fert_info:
        fert_info = {
            'recommendation': translate_text(fert_info['recommendation'], language),
            'npk': translate_text(fert_info['npk'], language),
            'notes': translate_text(fert_info['notes'], language),
        }
    
    return info, fert_info

model = load_disease_model()

# Labels from PlantVillage (39 classes, including background/healthy)
labels = [
    'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
    'Background_without_leaves', 'Blueberry___healthy', 'Cherry___Powdery_mildew', 'Cherry___healthy',
    'Corn___Cercospora_leaf_spot Gray_leaf_spot', 'Corn___Common_rust', 'Corn___Northern_Leaf_Blight', 'Corn___healthy',
    'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot', 'Peach___healthy',
    'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 'Potato___Early_blight', 'Potato___Late_blight',
    'Potato___healthy', 'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch', 'Strawberry___healthy', 'Tomato___Bacterial_spot', 'Tomato___Early_blight',
    'Tomato___Late_blight', 'Tomato___Leaf_Mold', 'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite', 'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus', 'Tomato___healthy'
]

def predict_image(img):
    # Ensure image is RGB (handle grayscale, RGBA, etc.)
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    img = img.resize((300, 300))
    img_array = np.array(img, dtype=np.float32)
    
    # Ensure correct shape [H, W, 3]
    if len(img_array.shape) == 2:  # Grayscale
        img_array = np.stack([img_array] * 3, axis=-1)
    elif img_array.shape[-1] == 4:  # RGBA
        img_array = img_array[..., :3]
    elif img_array.shape[-1] == 1:  # [H, W, 1]
        img_array = np.concatenate([img_array] * 3, axis=-1)
    
    # Add batch dimension
    img_array = np.expand_dims(img_array, axis=0)
    
    # Preprocess for EfficientNet (scale to [-1, 1])
    img_array = preprocess_input(img_array)
    
    # Get predictions
    prediction = model.predict(img_array, verbose=0)
    top_3_indices = np.argsort(prediction[0])[-3:][::-1]
    
    disease = labels[top_3_indices[0]]
    confidence = prediction[0][top_3_indices[0]] * 100
    
    # Return top 3 predictions for debugging
    top_3 = [(labels[idx], prediction[0][idx] * 100) for idx in top_3_indices]
    
    return disease, confidence, top_3

# --- Initialize Session State ---
if "page" not in st.session_state:
    st.session_state.page = "disease"
if "language" not in st.session_state:
    st.session_state.language = "English"

# --- Top Navigation Bar ---
def render_navbar():
    col1, col2, col3 = st.columns([2, 3, 2])
    
    with col1:
        st.markdown("""
        <div style="display: flex; align-items: center; gap: 8px; height: 100%;">
            <span style="font-size: 28px;">🌿</span>
            <div>
                <div style="font-size: 18px; font-weight: 700; color: #2E7D32; line-height: 1;">Agri-Smart</div>
                <div style="font-size: 10px; color: #A5D6A7; letter-spacing: 1px; text-transform: uppercase;">Detection</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        nav_col1, nav_col2, nav_col3 = st.columns(3)
        
        with nav_col1:
            if st.button("🔍 Disease Detection", use_container_width=True, 
                        key="nav_disease"):
                st.session_state.page = "disease"
                st.rerun()
        
        with nav_col2:
            if st.button("⛈️ Weather Alerts", use_container_width=True,
                        key="nav_weather"):
                st.session_state.page = "weather"
                st.rerun()
        
        with nav_col3:
            if st.button("🤖 Chatbot", use_container_width=True,
                        key="nav_chatbot"):
                st.session_state.page = "chatbot"
                st.rerun()
    
    with col3:
        # Language Selector
        selected_lang = st.selectbox(
            "Language",
            list(language_map.keys()),
            index=list(language_map.keys()).index(st.session_state.language),
            key="lang_select",
            label_visibility="collapsed"
        )
        if selected_lang != st.session_state.language:
            st.session_state.language = selected_lang
            st.rerun()

# Render navbar
st.markdown("""
<style>
    .nav-button-container {
        display: flex;
        gap: 8px;
        justify-content: center;
    }
    
    [data-testid="stHorizontalBlock"] > [data-testid="column"] button {
        border: 2px solid transparent !important;
        transition: all 0.3s ease !important;
    }
    
    [data-testid="stHorizontalBlock"] > [data-testid="column"] button:hover {
        background-color: rgba(165, 214, 167, 0.2) !important;
        border-color: #A5D6A7 !important;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
    background: linear-gradient(135deg, #2E7D32 0%, #1b5e20 100%);
    padding: 12px 24px;
    margin: -24px -24px 24px -24px;
    border-radius: 0;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
">
""", unsafe_allow_html=True)

render_navbar()

st.markdown("</div>", unsafe_allow_html=True)

def t(text):
    """Translate text to selected language."""
    return translate_text(text, st.session_state.language)

# --- Main App ---

if st.session_state.page == "disease":
    # Header
    st.markdown("""
    <div style="margin-bottom: 30px;">
        <h1 style="color: #2E7D32; margin-bottom: 8px;">🌱 Plant Disease Detection</h1>
        <p style="color: #666; font-size: 16px;">Upload a leaf image to identify diseases and get personalized treatment recommendations</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Upload Section
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.markdown("""
        <div style="text-align: center;">
            <div class="upload-icon">📸</div>
            <div class="upload-text">Upload Leaf Image</div>
            <div style="font-size: 13px; color: #999; margin-top: 8px;">JPG, PNG up to 10MB</div>
        </div>
        """, unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader(
            t("Upload Leaf Image"),
            type=["jpg", "png", "jpeg"],
            label_visibility="collapsed"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        if uploaded_file is not None:
            st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
            st.markdown('<div style="text-align: center;">Uploaded Image</div>', unsafe_allow_html=True)
            img = Image.open(uploaded_file)
            st.image(img, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
    
    # Prediction Section
    if uploaded_file is not None:
        st.markdown("---")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            predict_btn = st.button(
                "🔍 Predict Disease",
                use_container_width=True,
                key="predict_btn"
            )
        
        with col2:
            if uploaded_file:
                st.download_button(
                    "📥 Download Image",
                    data=uploaded_file.getvalue(),
                    file_name=uploaded_file.name,
                    mime=uploaded_file.type,
                    use_container_width=True
                )
        
        if predict_btn:
            if model is None:
                st.error(t("❌ Model is not loaded. Cannot perform prediction."))
            else:
                with st.spinner(t('🔄 Analyzing image...')):
                    disease, confidence, top_3 = predict_image(img)
                
                # Prediction Result Card
                st.markdown(f"""
                <div class="prediction-card">
                    <div class="prediction-label">🎯 Detected Condition</div>
                    <div class="prediction-disease">{t(disease.replace('___', ' - ').replace('_', ' '))}</div>
                    <div class="prediction-confidence">Confidence Score: <strong>{confidence:.2f}%</strong></div>
                </div>
                """, unsafe_allow_html=True)
                
                # Confidence Bar
                st.markdown('<div class="confidence-container">', unsafe_allow_html=True)
                st.markdown('<div class="confidence-label"><span>Prediction Confidence</span><span>{:.1f}%</span></div>'.format(confidence), unsafe_allow_html=True)
                st.markdown(f'<div class="confidence-bar"><div class="confidence-fill" style="width: {min(confidence, 100)}%;"></div></div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Alternative Predictions
                st.markdown('<div class="alt-predictions">', unsafe_allow_html=True)
                st.markdown('<div style="font-weight: 600; margin-bottom: 12px; color: #333;">Top 3 Predictions</div>', unsafe_allow_html=True)
                for i, (pred_disease, pred_conf) in enumerate(top_3, 1):
                    pred_display = pred_disease.replace('___', ' - ').replace('_', ' ')
                    bg_color = "#f8f9fa" if i > 1 else "#ffffff"
                    st.markdown(f"""
                    <div class="prediction-item">
                        <span class="prediction-name">#{i} {pred_display}</span>
                        <span class="prediction-score">{pred_conf:.1f}%</span>
                    </div>
                    """, unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Disease Information Tabs
                st.markdown("---")
                info, fert_info = get_cached_disease_info(disease, st.session_state.language)
                
                if info:
                    tab1, tab2, tab3 = st.tabs([t("📋 Disease Info"), t("⚕️ Treatment"), t("🌾 Fertilizer")])
                    
                    with tab1:
                        st.markdown('<div class="info-card">', unsafe_allow_html=True)
                        st.markdown(f'<div class="info-card-title">Description</div>', unsafe_allow_html=True)
                        st.markdown(f'<div class="info-card-content">{info["description"]}</div>', unsafe_allow_html=True)
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                        st.markdown('<div class="info-card">', unsafe_allow_html=True)
                        st.markdown(f'<div class="info-card-title">Prevention Steps</div>', unsafe_allow_html=True)
                        st.markdown(f'<div class="info-card-content">{info["prevention"]}</div>', unsafe_allow_html=True)
                        st.markdown('</div>', unsafe_allow_html=True)
                    
                    with tab2:
                        st.markdown('<div class="info-card">', unsafe_allow_html=True)
                        st.markdown(f'<div class="info-card-title">🌿 Organic Treatment</div>', unsafe_allow_html=True)
                        st.markdown(f'<div class="info-card-content">{info["organic"]}</div>', unsafe_allow_html=True)
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                        st.markdown('<div class="info-card" style="border-left-color: #ff9800;">', unsafe_allow_html=True)
                        st.markdown(f'<div class="info-card-title" style="color: #ff9800;">⚗️ Chemical Treatment</div>', unsafe_allow_html=True)
                        st.markdown(f'<div class="info-card-content">{info["chemical"]}</div>', unsafe_allow_html=True)
                        st.markdown('</div>', unsafe_allow_html=True)
                    
                    with tab3:
                        st.markdown('<div class="info-card">', unsafe_allow_html=True)
                        st.markdown(f'<div class="info-card-title">💡 Recommendation</div>', unsafe_allow_html=True)
                        st.markdown(f'<div class="info-card-content">{fert_info["recommendation"]}</div>', unsafe_allow_html=True)
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                            st.markdown('<div class="metric-label">NPK Values</div>', unsafe_allow_html=True)
                            st.markdown(f'<div class="metric-value" style="font-size: 18px;">{fert_info["npk"]}</div>', unsafe_allow_html=True)
                            st.markdown('</div>', unsafe_allow_html=True)
                        
                        with col2:
                            st.markdown('<div class="info-card">', unsafe_allow_html=True)
                            st.markdown(f'<div class="info-card-title">Notes</div>', unsafe_allow_html=True)
                            st.markdown(f'<div class="info-card-content">{fert_info["notes"]}</div>', unsafe_allow_html=True)
                            st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Download Report
                    st.markdown("---")
                    report_content = f"""
                    🌱 PLANT DISEASE DIAGNOSIS REPORT
                    =====================================
                    
                    Detected Condition: {disease.replace('___', ' - ')}
                    Confidence Score: {confidence:.2f}%
                    Date: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}
                    
                    DESCRIPTION:
                    {info['description']}
                    
                    ORGANIC TREATMENT:
                    {info['organic']}
                    
                    CHEMICAL TREATMENT:
                    {info['chemical']}
                    
                    PREVENTION STEPS:
                    {info['prevention']}
                    
                    FERTILIZER RECOMMENDATION:
                    {fert_info['recommendation']}
                    
                    NPK VALUES: {fert_info['npk']}
                    
                    NOTES: {fert_info['notes']}
                    """
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.download_button(
                            label="📄 Download Report (TXT)",
                            data=report_content,
                            file_name=f"diagnosis_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    
                    with col2:
                        st.info("✅ Report generated successfully. Download to save your diagnosis.")
                else:
                    st.warning(t("⚠️ No detailed information available for this condition."))

elif st.session_state.page == "weather":
    # Header
    st.markdown("""
    <div style="margin-bottom: 30px;">
        <h1 style="color: #2E7D32; margin-bottom: 8px;">⛈️ Weather-Based Disease Alerts</h1>
        <p style="color: #666; font-size: 16px;">Get real-time weather data and disease risk predictions for your location</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Input Section
    st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    with col1:
        city = st.text_input(t("Enter City Name"), "Bangalore", label_visibility="collapsed", placeholder="e.g., Bangalore, Delhi, Mumbai")
    with col2:
        check_btn = st.button("🔍 Check Alerts", use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    if check_btn:
        if not city:
            st.warning(t("⚠️ Please enter a city name."))
        else:
            with st.spinner(t("🌍 Fetching weather data...")):
                weather = get_weather_data(city)
                
            if "error" in weather:
                st.error(f"❌ {t('Error')}: {weather['error']}")
            else:
                # Weather Cards
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">🌡️ Temperature</div>
                        <div class="metric-value">{weather['temperature']}°C</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">💧 Humidity</div>
                        <div class="metric-value">{weather['humidity']}%</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col3:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">☁️ Condition</div>
                        <div class="metric-value" style="font-size: 16px;">{t(weather['description'])}</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col4:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">📍 Location</div>
                        <div class="metric-value" style="font-size: 16px;">{city}</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Risk Analysis
                st.markdown("---")
                risk = predict_disease_risk(weather)
                
                st.markdown(f'<h2 style="color: #2E7D32; margin-bottom: 20px;">🎯 Disease Risk Analysis</h2>', unsafe_allow_html=True)
                
                if risk["risk_level"] == "High":
                    st.markdown(f"""
                    <div class="dashboard-card" style="border-left-color: #d32f2f; background: #ffebee;">
                        <div style="color: #d32f2f; font-weight: 700; font-size: 16px; margin-bottom: 12px;">🚨 HIGH RISK</div>
                        <div style="color: #c62828; line-height: 1.6;">{t(risk['message'])}</div>
                    </div>
                    """, unsafe_allow_html=True)
                elif risk["risk_level"] == "Medium":
                    st.markdown(f"""
                    <div class="dashboard-card" style="border-left-color: #f57c00; background: #fff3e0;">
                        <div style="color: #f57c00; font-weight: 700; font-size: 16px; margin-bottom: 12px;">⚠️ MEDIUM RISK</div>
                        <div style="color: #e65100; line-height: 1.6;">{t(risk['message'])}</div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="dashboard-card" style="border-left-color: #2E7D32; background: #f1f8e9;">
                        <div style="color: #2E7D32; font-weight: 700; font-size: 16px; margin-bottom: 12px;">✅ LOW RISK</div>
                        <div style="color: #558b2f; line-height: 1.6;">{t(risk['message'])}</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown(f"""
                <div class="dashboard-card">
                    <div style="font-weight: 600; margin-bottom: 12px;">💡 Recommendations:</div>
                    <ul style="margin: 0; padding-left: 20px; color: #555; line-height: 1.8;">
                        <li>Monitor your crops regularly</li>
                        <li>Ensure proper irrigation practices</li>
                        <li>Apply preventative treatments if risk is high</li>
                        <li>Maintain good air circulation in fields</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)

elif st.session_state.page == "chatbot":
    # Header
    st.markdown("""
    <div style="margin-bottom: 30px;">
        <h1 style="color: #2E7D32; margin-bottom: 8px;">🤖 AI Farmer Assistant</h1>
        <p style="color: #666; font-size: 16px;">Ask me any agriculture-related questions and get instant expert advice</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Chat container
    st.markdown('<div style="background: #ffffff; padding: 18px; border-radius: 12px;">', unsafe_allow_html=True)
    
    # Display chat history
    if len(st.session_state.messages) == 0:
        st.markdown("""
        <div style="text-align: center; padding: 40px 20px; color: #999;">
            <div style="font-size: 32px; margin-bottom: 12px;">👋</div>
            <div style="font-size: 14px; font-weight: 600;">Welcome to AI Farmer Assistant</div>
            <div style="font-size: 13px; margin-top: 8px;">Ask questions about:</div>
            <div style="font-size: 12px; margin-top: 8px; line-height: 1.8;">
                • Disease prevention & treatment<br>
                • Fertilizer recommendations<br>
                • Watering & irrigation tips<br>
                • Crop management advice
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        for msg in st.session_state.messages:
            if msg["role"] == "user":
                st.markdown(f"""
                <div style="display: flex; justify-content: flex-end; margin-bottom: 12px;">
                    <div class="chat-bubble user-msg" style="max-width: 75%;">
                        {t(msg['content'])}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="display: flex; justify-content: flex-start; margin-bottom: 12px;">
                    <div class="chat-bubble bot-msg" style="max-width: 75%;">
                        {t(msg['content'])}
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Chat input section
    st.markdown('---')
    
    col1, col2 = st.columns([6, 1])
    with col1:
        user_input = st.text_input(
            "Message",
            placeholder=t("Type your question... (e.g., 'How to prevent leaf blight?')"),
            label_visibility="collapsed"
        )
    with col2:
        send_btn = st.button("📤 Send", use_container_width=True)
    
    if send_btn and user_input:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Get bot response
        with st.spinner("🤔 Thinking..."):
            response = get_chatbot_response(user_input)
        st.session_state.messages.append({"role": "bot", "content": response})
        
        # Rerun to display new messages
        st.rerun()
