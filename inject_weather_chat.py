import os

# --- Inject Weather into Services ---
services_path = 'templates/services.html'
with open(services_path, 'r', encoding='utf-8') as f:
    services_content = f.read()

weather_html = """
    <!-- Weather Alerts Section -->
    <section id="weather-alerts" class="section" style="padding: 60px 0; background-color: #f1f8e9;">
      <div class="container" data-aos="fade-up">
        <div class="section-title">
          <h2>WEATHER ALERTS</h2>
          <p>Real-time Weather & Disease Risk Predictions</p>
        </div>

        <div class="row justify-content-center">
          <div class="col-lg-8">
            <div class="card shadow-sm border-0" style="border-radius: 12px;">
              <div class="card-body p-4">
                <form id="weather-form" class="d-flex align-items-center mb-4">
                  <input type="text" id="city-input" class="form-control form-control-lg me-2" placeholder="Enter City Name (e.g., Bangalore)" required>
                  <button type="submit" class="btn btn-success btn-lg px-4" style="background-color: #2E7D32; border: none;">Check</button>
                </form>

                <div id="weather-loading" class="text-center" style="display: none;">
                  <div class="spinner-border text-success" role="status"></div>
                  <p>Fetching weather data...</p>
                </div>

                <div id="weather-result" style="display: none;">
                  <div class="row text-center mb-4">
                    <div class="col-6 col-md-3">
                      <h6 class="text-muted text-uppercase mb-1">Temperature</h6>
                      <h3 class="text-success fw-bold" id="w-temp"></h3>
                    </div>
                    <div class="col-6 col-md-3">
                      <h6 class="text-muted text-uppercase mb-1">Humidity</h6>
                      <h3 class="text-success fw-bold" id="w-hum"></h3>
                    </div>
                    <div class="col-6 col-md-3">
                      <h6 class="text-muted text-uppercase mb-1">Condition</h6>
                      <h5 class="text-dark fw-bold mt-2" id="w-cond"></h5>
                    </div>
                    <div class="col-6 col-md-3">
                      <h6 class="text-muted text-uppercase mb-1">Location</h6>
                      <h5 class="text-dark fw-bold mt-2" id="w-loc"></h5>
                    </div>
                  </div>

                  <h5 class="fw-bold" style="color: #2E7D32;">Disease Risk Analysis</h5>
                  <div id="risk-alert" class="alert mt-3" role="alert">
                    <h6 class="alert-heading fw-bold" id="risk-level"></h6>
                    <p class="mb-0" id="risk-msg"></p>
                  </div>
                </div>

                <div id="weather-error" class="alert alert-danger" style="display: none;"></div>

              </div>
            </div>
          </div>
        </div>
      </div>
    </section><!-- /Weather Alerts Section -->
"""

weather_script = """
  <!-- Weather Logic -->
  <script>
    document.getElementById('weather-form').addEventListener('submit', async (e) => {
      e.preventDefault();
      const city = document.getElementById('city-input').value;
      if(!city) return;

      document.getElementById('weather-loading').style.display = 'block';
      document.getElementById('weather-result').style.display = 'none';
      document.getElementById('weather-error').style.display = 'none';

      try {
        const res = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
        const data = await res.json();
        
        if(!res.ok) throw new Error(data.error || 'Failed to fetch weather');

        document.getElementById('w-temp').innerText = data.weather.temperature + '°C';
        document.getElementById('w-hum').innerText = data.weather.humidity + '%';
        document.getElementById('w-cond').innerText = data.weather.description;
        document.getElementById('w-loc').innerText = city;

        const riskAlert = document.getElementById('risk-alert');
        const level = data.risk.risk_level;
        document.getElementById('risk-level').innerText = level + ' RISK';
        document.getElementById('risk-msg').innerText = data.risk.message;

        riskAlert.className = 'alert mt-3'; // reset
        if(level === 'High') riskAlert.classList.add('alert-danger');
        else if(level === 'Medium') riskAlert.classList.add('alert-warning');
        else riskAlert.classList.add('alert-success');

        document.getElementById('weather-result').style.display = 'block';
      } catch (err) {
        document.getElementById('weather-error').innerText = err.message;
        document.getElementById('weather-error').style.display = 'block';
      } finally {
        document.getElementById('weather-loading').style.display = 'none';
      }
    });
  </script>
"""

services_target = "    <!-- Services Section -->"
if weather_html not in services_content and services_target in services_content:
    services_content = services_content.replace(services_target, weather_html + "\n" + services_target)
    services_content = services_content.replace("</body>", weather_script + "\n</body>")
    with open(services_path, 'w', encoding='utf-8') as f:
        f.write(services_content)
    print("Injected Weather into services.html")


# --- Inject Chatbot into Contact ---
contact_path = 'templates/contact.html'
with open(contact_path, 'r', encoding='utf-8') as f:
    contact_content = f.read()

chatbot_html = """
          <div class="col-lg-8">
            <div class="card shadow-sm border-0 h-100">
              <div class="card-header bg-success text-white">
                <h5 class="mb-0 py-2"><i class="bi bi-robot me-2"></i>AI Farmer Assistant</h5>
              </div>
              <div class="card-body d-flex flex-column" style="height: 400px; background-color: #f8f9fa;">
                <div id="chat-box" class="flex-grow-1 overflow-auto mb-3" style="padding-right: 10px;">
                  <div class="d-flex justify-content-start mb-3">
                    <div class="p-3 rounded bg-white border shadow-sm" style="max-width: 80%;">
                      👋 Hello! I am your AI Farmer Assistant. Ask me anything about crop management, diseases, or fertilizers.
                    </div>
                  </div>
                </div>
                <form id="chat-form" class="mt-auto d-flex">
                  <input type="text" id="chat-input" class="form-control me-2" placeholder="Type your question..." required>
                  <button type="submit" class="btn btn-success"><i class="bi bi-send"></i></button>
                </form>
              </div>
            </div>
          </div><!-- End Chatbot -->
"""

chat_script = """
  <!-- Chatbot Logic -->
  <script>
    document.getElementById('chat-form').addEventListener('submit', async (e) => {
      e.preventDefault();
      const inputEl = document.getElementById('chat-input');
      const msg = inputEl.value.trim();
      if(!msg) return;

      const chatBox = document.getElementById('chat-box');

      // Add User message
      chatBox.innerHTML += `
        <div class="d-flex justify-content-end mb-3">
          <div class="p-3 rounded text-white shadow-sm" style="background-color: #2E7D32; max-width: 80%;">
            ${msg}
          </div>
        </div>
      `;
      inputEl.value = '';
      chatBox.scrollTop = chatBox.scrollHeight;

      // Add Loading indicator
      const loadingId = 'loading-' + Date.now();
      chatBox.innerHTML += `
        <div id="${loadingId}" class="d-flex justify-content-start mb-3">
          <div class="p-3 rounded bg-white border shadow-sm text-muted" style="max-width: 80%;">
            <div class="spinner-grow spinner-grow-sm text-success" role="status"></div> Thinking...
          </div>
        </div>
      `;
      chatBox.scrollTop = chatBox.scrollHeight;

      try {
        const res = await fetch('/api/chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ message: msg })
        });
        const data = await res.json();
        
        document.getElementById(loadingId).remove();

        if(!res.ok) throw new Error(data.error || 'Failed to get response');

        // Add Bot message
        chatBox.innerHTML += `
          <div class="d-flex justify-content-start mb-3">
            <div class="p-3 rounded bg-white border shadow-sm" style="max-width: 80%;">
              ${data.response.replace(/\\n/g, '<br>')}
            </div>
          </div>
        `;
      } catch (err) {
        document.getElementById(loadingId).remove();
        chatBox.innerHTML += `
          <div class="d-flex justify-content-start mb-3">
            <div class="p-3 rounded bg-danger text-white shadow-sm" style="max-width: 80%;">
              Error: ${err.message}
            </div>
          </div>
        `;
      } finally {
        chatBox.scrollTop = chatBox.scrollHeight;
      }
    });
  </script>
"""

# Replace PHP form with Chatbot
import re
# Regex to find the <div class="col-lg-8"> ... </form>\n          </div><!-- End Contact Form --> block
pattern = r'<div class="col-lg-8">\s*<form action="forms/contact\.php".*?</div><!-- End Contact Form -->'
if re.search(pattern, contact_content, re.DOTALL):
    contact_content = re.sub(pattern, chatbot_html, contact_content, flags=re.DOTALL)
    contact_content = contact_content.replace("</body>", chat_script + "\n</body>")
    with open(contact_path, 'w', encoding='utf-8') as f:
        f.write(contact_content)
    print("Injected Chatbot into contact.html")
else:
    print("Could not find contact form in contact.html to replace.")

