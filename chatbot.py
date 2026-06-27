import re
import requests

# Simple rule-based chatbot responses
faq_data = {
    r'.*\b(prevent|prevention|stop)\b.*\b(leaf blight|blight)\b.*':
        "To prevent leaf blight, ensure good air circulation by spacing plants, avoid overhead watering, and apply preventative copper-based fungicides if weather is consistently wet.",

    r'.*\b(best fertilizer|fertilizer)\b.*\b(tomato|tomatoes)\b.*':
        "The best fertilizer for tomatoes is one low in nitrogen and high in phosphorus and potassium (like a 5-10-10 blend).",

    r'.*\b(organic pesticide|organic treatment)\b.*\b(apple scab)\b.*':
        "For Apple Scab, organic treatments include Neem oil spray, liquid copper soap, and sulfur-based fungicides.",

    r'.*\b(water|watering)\b.*\b(how much|often)\b.*':
        "Most vegetable plants need about 1 to 1.5 inches of water per week.",

    r'.*\b(yellow leaves|leaves turning yellow)\b.*':
        "Yellow leaves can be caused by overwatering, underwatering, or nutrient deficiencies.",

    r'.*\b(hello|hi|hey)\b.*':
        "Hello! I'm your AI Farmer Assistant 🌱",

    r'.*\b(thank you|thanks)\b.*':
        "You're welcome! Happy farming!"
}


def ask_ollama(prompt):
    url = "http://localhost:11434/api/generate"

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(url, json=payload, timeout=60)

        print("Status:", response.status_code)
        print("Response:", response.text)

        if response.status_code == 200:
            return response.json()["response"]
        else:
            return None

    except Exception as e:
        print("Error:", e)
        return None


def get_chatbot_response(user_input):
    user_input = user_input.lower()

    # First check rule-based answers
    for pattern, response in faq_data.items():
        if re.match(pattern, user_input):
            return response

    # If no match, try Ollama with timeout
    prompt = f"""
    You are an agricultural expert chatbot.
    Answer the user's farming question clearly and briefly.

    User: {user_input}
    """

    ollama_response = ask_ollama(prompt)
    if ollama_response:
        return ollama_response
    
    # Fallback response
    return "I'm not sure about that. Try asking about disease prevention, fertilizers, or watering. You can also contact a local agricultural expert for detailed advice."