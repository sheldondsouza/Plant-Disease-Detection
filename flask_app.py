import os
import io
import tensorflow as tf
import numpy as np
import pandas as pd
from tensorflow.keras.applications.efficientnet import preprocess_input
from PIL import Image
from flask import Flask, render_template, request, jsonify, url_for, send_file

from disease_info import disease_data
from fertilizer_info import get_fertilizer_info
from weather_alert import get_weather_data, predict_disease_risk
from translator import translate_text, language_map
from chatbot import get_chatbot_response

app = Flask(__name__)

from model_utils import load_model_with_quantization

# --- Load Model ---
MODEL_PATH = "./final_plant_disease_model.keras/"
model = None
if os.path.exists(MODEL_PATH):
    model = load_model_with_quantization(MODEL_PATH, compile=False)
else:
    print(f"Warning: Model not found at {MODEL_PATH}")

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
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    img = img.resize((300, 300))
    img_array = np.array(img, dtype=np.float32)
    
    if len(img_array.shape) == 2:
        img_array = np.stack([img_array] * 3, axis=-1)
    elif img_array.shape[-1] == 4:
        img_array = img_array[..., :3]
    elif img_array.shape[-1] == 1:
        img_array = np.concatenate([img_array] * 3, axis=-1)
        
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)
    
    prediction = model.predict(img_array, verbose=0)
    top_3_indices = np.argsort(prediction[0])[-3:][::-1]
    
    disease = labels[top_3_indices[0]]
    confidence = float(prediction[0][top_3_indices[0]] * 100)
    
    top_3 = [{"disease": labels[idx], "confidence": float(prediction[0][idx] * 100)} for idx in top_3_indices]
    return disease, confidence, top_3

def get_disease_info_dict(disease, language="English"):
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

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about.html')
def about():
    return render_template('about.html')

@app.route('/services.html')
def services():
    return render_template('services.html')

@app.route('/contact.html')
def contact():
    return render_template('contact.html')

@app.route('/testimonials.html')
def testimonials():
    return render_template('testimonials.html')

@app.route('/blog.html')
def blog():
    return render_template('blog.html')

@app.route('/blog-details.html')
def blog_details():
    return render_template('blog-details.html')

@app.route('/api/predict', methods=['POST'])
def predict_endpoint():
    if model is None:
        return jsonify({"error": "Model is not loaded"}), 500
        
    if 'image' not in request.files:
        return jsonify({"error": "No image provided"}), 400
        
    file = request.files['image']
    if file.filename == '':
        return jsonify({"error": "No image selected"}), 400
        
    language = request.form.get('language', 'English')
        
    try:
        img = Image.open(file.stream)
        disease, confidence, top_3 = predict_image(img)
        info, fert_info = get_disease_info_dict(disease, language)
        
        disease_display = disease.replace('___', ' - ').replace('_', ' ')
        
        return jsonify({
            "disease": disease_display,
            "raw_disease": disease,
            "confidence": confidence,
            "top_3": [{"disease": d["disease"].replace('___', ' - ').replace('_', ' '), "confidence": d["confidence"]} for d in top_3],
            "info": info,
            "fert_info": fert_info
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/weather', methods=['GET'])
def weather_endpoint():
    city = request.args.get('city')
    if not city:
        return jsonify({"error": "City is required"}), 400
        
    weather = get_weather_data(city)
    if "error" in weather:
        return jsonify(weather), 400
        
    risk = predict_disease_risk(weather)
    return jsonify({
        "weather": weather,
        "risk": risk
    })

@app.route('/api/chat', methods=['POST'])
def chat_endpoint():
    data = request.json
    if not data or 'message' not in data:
        return jsonify({"error": "Message is required"}), 400
        
    message = data['message']
    response = get_chatbot_response(message)
    return jsonify({"response": response})

if __name__ == '__main__':
    app.run(debug=True)
