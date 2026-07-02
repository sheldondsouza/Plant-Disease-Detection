"""
Unified launcher for Agri-Smart
Runs both Flask website and Streamlit app simultaneously
"""

import subprocess
import time
import webbrowser
import os
from threading import Thread

def run_flask():
    """Run Flask application on port 5000"""
    print("🌐 Starting Flask Website on http://localhost:5000...")
    subprocess.run(['python', 'website.py'])

def run_streamlit():
    """Run Streamlit application on port 8501"""
    print("🔍 Starting Streamlit Detection App on http://localhost:8502...")
    time.sleep(2)  # Wait for Flask to start
    # Disable CORS and XSRF protection for local iframe embedding.
    # NOTE: This reduces strict protections and is intended for local/dev use only.
    env = os.environ.copy()
    env['STREAMLIT_SERVER_ENABLE_CORS'] = 'false'
    env['STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION'] = 'false'
    env['STREAMLIT_SERVER_HEADLESS'] = 'true'
    subprocess.run([
        'streamlit', 'run', 'app.py',
        '--server.port', '8502',
        '--server.headless', 'true',
    ], env=env)

def main():
    """Start both applications"""
    print("=" * 60)
    print("🌿 Agri-Smart - Integrated Platform")
    print("=" * 60)
    print()
    print("Starting both applications...")
    print()
    
    # Start Flask in a separate thread
    flask_thread = Thread(target=run_flask, daemon=True)
    flask_thread.start()
    
    # Start Streamlit in a separate thread
    streamlit_thread = Thread(target=run_streamlit, daemon=True)
    streamlit_thread.start()
    
    print()
    print("=" * 60)
    print("✅ Both applications are starting...")
    print("=" * 60)
    print()
    print("📍 Flask Marketing Website:")
    print("   → http://localhost:5000")
    print()
    print("🔍 Streamlit Detection App:")
    print("   → http://localhost:8502")
    print()
    print("Press Ctrl+C to stop both applications")
    print()
    
    # Wait for both threads to complete
    try:
        flask_thread.join()
        streamlit_thread.join()
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down applications...")

if __name__ == '__main__':
    main()
