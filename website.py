from flask import Flask, render_template, request, redirect, session, url_for
import os
from translator import translate_text, language_map

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'dev-secret-key')


def _t(text):
    lang = session.get('language', 'English')
    try:
        return translate_text(text, lang)
    except Exception:
        return text

# Register translation helper in Jinja globals
app.jinja_env.globals['t'] = _t
app.jinja_env.globals['LANGUAGE_MAP'] = list(language_map.keys())

@app.route('/')
def home():
    """Home/Landing page"""
    return render_template('home.html')


@app.route('/set_language')
def set_language():
    """Set language in session and redirect back"""
    lang = request.args.get('lang') or 'English'
    if lang not in language_map:
        lang = 'English'
    session['language'] = lang
    # Redirect back to referring page
    ref = request.referrer or url_for('home')
    return redirect(ref)

@app.route('/features')
def features():
    """Features page"""
    return render_template('features.html')

@app.route('/about')
def about():
    """About page"""
    return render_template('about_page.html')

@app.route('/app')
def app_embed():
    """Embed Streamlit app in Flask"""
    return render_template('app_embed.html')

@app.route('/contact')
def contact():
    """Contact page"""
    return render_template('contact_page.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
