from deep_translator import GoogleTranslator

# Supported languages in the system mapping to deep_translator language codes
language_map = {
    'English': 'en',
    'Kannada': 'kn',
    'Hindi': 'hi',
    'Tamil': 'ta',
    'Telugu': 'te'
}

# Cache to avoid redundant translations
_translation_cache = {}
_translator_cache = {}

def get_translator(target_language_name):
    """Get or create a cached translator for the target language."""
    if target_language_name not in _translator_cache:
        target_lang_code = language_map.get(target_language_name, 'en')
        _translator_cache[target_language_name] = GoogleTranslator(source='auto', target=target_lang_code)
    return _translator_cache[target_language_name]

def translate_text(text, target_language_name):
    """
    Translates text to the target language with caching.
    If the target language is English, returns the original text.
    """
    if target_language_name == 'English' or not text:
        return text
    
    # Create cache key
    cache_key = (text, target_language_name)
    if cache_key in _translation_cache:
        return _translation_cache[cache_key]
    
    target_lang_code = language_map.get(target_language_name, 'en')
    
    try:
        translator = get_translator(target_language_name)
        translated_text = translator.translate(text)
        _translation_cache[cache_key] = translated_text
        return translated_text
    except Exception as e:
        print(f"Translation Error: {e}")
        return text # Fallback to original text if translation fails
