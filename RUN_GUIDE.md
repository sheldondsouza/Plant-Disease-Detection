# 🌿 Agri-Smart - Plant Disease Detection System

Complete AI-powered agricultural platform with both a **marketing website** and **detection app**.

## 📁 Project Structure

```
plantDisease/
├── app.py                 # Streamlit detection app
├── website.py            # Flask marketing website
├── run_all.py            # ⭐ Unified launcher (NEW)
├── requirements.txt      # Python dependencies
├── templates/
│   ├── base.html        # Base template with navbar/footer
│   ├── home.html        # Landing page
│   ├── features.html    # Features page
│   ├── about_page.html  # About page
│   ├── contact_page.html # Contact & FAQ
│   └── app_embed.html   # ⭐ Embedded Streamlit app (NEW)
├── static/
│   └── css/
│       └── style.css    # Website styling
├── disease_info.py      # Disease database
├── chatbot.py           # AI chatbot
├── weather_alert.py     # Weather integration
├── translator.py        # Multi-language support
└── final_plant_disease_model.keras/  # AI model
```

## 🚀 Quick Start - RECOMMENDED

### ⭐ Run Everything in One Command:
```bash
python run_all.py
```

This starts both applications simultaneously:
- **Flask Website** on http://localhost:5000
- **Streamlit App** on http://localhost:8501

Just open http://localhost:5000 in your browser and click "Launch App →" to access the detection app embedded within the website!

---

## 🔧 Alternative: Run Separately

### Option 1: Run Both in Separate Terminals

**Terminal 1 - Marketing Website (Port 5000):**
```bash
pip install flask
python website.py
```
Visit: http://localhost:5000

**Terminal 2 - Detection App (Port 8501):**
```bash
pip install -r requirements.txt
streamlit run app.py
```
Visit: http://localhost:8501

---

### Option 2: Run Only Detection App

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

### Option 3: Run Only Website

```bash
pip install flask
python website.py
```

## 🌐 Website Pages

### Marketing Website (Flask)
- **Home** (`/`) - Landing page with features overview
- **Features** (`/features`) - Detailed feature list and tech specs
- **About** (`/about`) - Mission, journey, and impact
- **Contact** (`/contact`) - Contact form and FAQ
- **Launch App** (`/app`) - **Embedded Streamlit detection app**

### Detection App (Streamlit)
- **🔍 Disease Detection** - Upload images, get predictions
- **⛈️ Weather Alerts** - Weather + disease risk analysis
- **🤖 Chatbot** - Ask agricultural questions

## 🎯 Features

✅ **AI Disease Detection** - 39+ diseases, 95%+ accuracy
✅ **Multi-Language** - English, Hindi, Kannada, Tamil, Telugu
✅ **Treatment Recommendations** - Organic & chemical options
✅ **Fertilizer Guidance** - NPK-based recommendations
✅ **Weather Integration** - Real-time disease risk alerts
✅ **AI Chatbot** - Expert agricultural advice
✅ **100% Free** - No subscriptions or hidden fees

## 📦 Installation

1. **Clone/Extract the project:**
```bash
cd c:\Users\SheldonDsouza\OneDrive\Desktop\plantDisease
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt flask
```

3. **Run unified launcher:**
```bash
python run_all.py
```

Then open: **http://localhost:5000**

## 🛠️ Technology Stack

- **Backend**: Python 3.8+
- **Web Framework**: Flask (website) + Streamlit (app)
- **AI/ML**: TensorFlow/Keras (EfficientNet)
- **Languages**: Google Translate API
- **Weather**: Open Weather Map API
- **Chatbot**: Ollama LLM

## 🎨 Design

Both applications use a cohesive **green Tabler-inspired theme**:
- Primary Green: #2E7D32
- Light Green: #A5D6A7
- Clean, modern UI with responsive layouts
- Professional card-based design

## 📊 Model Details

- **Architecture**: EfficientNet-based deep learning
- **Dataset**: PlantVillage (54,000+ images)
- **Classes**: 39 plant diseases
- **Crops**: 14 types (Apple, Tomato, Corn, Potato, etc.)
- **Accuracy**: 95%+ on test dataset
- **Input Size**: 300x300 pixels
- **Performance**: <2 seconds per prediction

## 🌍 Supported Languages

1. English
2. Hindi
3. Kannada
4. Tamil
5. Telugu

## 🔧 Configuration

### Unified Launcher (run_all.py)
- Starts Flask on port 5000
- Starts Streamlit on port 8501
- Both run in parallel threads
- Press Ctrl+C to stop both

### Flask Website
- **Port**: 5000 (default)
- **Debug Mode**: ON (auto-reload on changes)
- Change in `website.py`: `app.run(debug=True, port=5000)`

### Streamlit App
- **Port**: 8501 (default)
- **Model Path**: `./final_plant_disease_model.keras/`

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Flask - use different port
# Edit website.py, change: app.run(debug=True, port=5001)

# Streamlit
streamlit run app.py --server.port 8502
```

### Model Not Loading
- Ensure `final_plant_disease_model.keras/` exists
- Check folder contains: `config.json`, `metadata.json`, `model.weights.h5`

### Dependencies Missing
```bash
pip install --upgrade -r requirements.txt flask
```

### Slow Performance
- First run caches model (~1-2 min)
- Subsequent runs are instant
- Clear cache if issues persist: `streamlit cache clear`

### Streamlit Not Showing in Flask
- Make sure Streamlit app is running (started by run_all.py)
- Wait 5-10 seconds for Streamlit to fully start
- Try refreshing the page (Ctrl+R)

## 📋 requirements.txt

Essential packages:
```
streamlit>=1.0.0
tensorflow>=2.10
pillow>=9.0
numpy>=1.21
pandas>=1.3
requests>=2.27
deep-translator>=1.11
flask>=2.0.0
```

## 🎓 Usage Examples

### Disease Detection (via Website)
1. Visit http://localhost:5000
2. Click "Launch App →" button
3. Upload leaf image in embedded Streamlit app
4. Click "Predict Disease"
5. View results, treatments, fertilizer recommendations

### Weather Alerts
1. In the embedded app, navigate to Weather Alerts
2. Enter city name
3. View weather + disease risk level
4. Get preventative recommendations

### Chatbot
1. In the embedded app, navigate to Chatbot
2. Ask agriculture questions
3. Get instant expert advice

## 📞 Support

- **Email**: support@agrismart.com
- **Website**: http://localhost:5000
- **App**: Embedded in website at /app route

## 📜 License

Built for farmers. Free and open for educational use.

## 🙏 Credits

- **AI Model**: Trained on PlantVillage dataset
- **Framework**: Streamlit + Flask
- **Libraries**: TensorFlow, PIL, Requests
- **Design**: Tabler-inspired UI

---

**Ready to start?** 🚀

```bash
python run_all.py
```

Then visit: **http://localhost:5000** ✨

