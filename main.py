import streamlit as st
import tensorflow as tf
import numpy as np
from tensorflow.keras.applications.efficientnet import preprocess_input
from PIL import Image
from disease_info import disease_data

from model_utils import load_model_with_quantization

# Load model
model = load_model_with_quantization(
    "./final_plant_disease_model.keras/",
    compile=False
)

labels = [
    'Apple___Apple_scab',
    'Apple___Black_rot',
    'Apple___Cedar_apple_rust',
    'Apple___healthy',
    'Background_without_leaves',
    'Blueberry___healthy',
    'Cherry___Powdery_mildew',
    'Cherry___healthy',
    'Corn___Cercospora_leaf_spot Gray_leaf_spot',
    'Corn___Common_rust',
    'Corn___Northern_Leaf_Blight',
    'Corn___healthy',
    'Grape___Black_rot',
    'Grape___Esca_(Black_Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
    'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)',
    'Peach___Bacterial_spot',
    'Peach___healthy',
    'Pepper,_bell___Bacterial_spot',
    'Pepper,_bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Raspberry___healthy',
    'Soybean___healthy',
    'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch',
    'Strawberry___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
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
    
    disease = labels[np.argmax(prediction)]
    confidence = np.max(prediction) * 100
    
    return disease, confidence


st.title("🌿 Plant Disease Detection System")
st.write("Upload a leaf image to detect disease and get recommendations.")

uploaded_file = st.file_uploader("Upload Leaf Image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    img = Image.open(uploaded_file)
    st.image(img, caption="Uploaded Image", use_container_width=True)

    if st.button("Predict"):
        disease, confidence = predict_image(img)

        st.success(f"Detected Disease: {disease}")
        st.info(f"Confidence: {confidence:.2f}%")

        if disease in disease_data:
            info = disease_data[disease]

            st.subheader("Disease Description")
            st.write(info["description"])

            st.subheader("Organic Treatment")
            st.write(info["organic"])

            st.subheader("Chemical Treatment")
            st.write(info["chemical"])

            st.subheader("Fertilizer Recommendation")
            st.write(info["fertilizer"])
        else:
            st.warning("No recommendation data available.")