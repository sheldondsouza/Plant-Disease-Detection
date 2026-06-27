import os

file_path = 'templates/index.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# HTML to insert
ai_section = """
    <!-- AI Detection Section -->
    <section id="ai-detection" class="section" style="padding: 60px 0; background-color: #f8f9fa;">
      <div class="container" data-aos="fade-up">
        <div class="section-title">
          <h2>DISEASE DETECTION</h2>
          <p>Upload a Leaf Image for AI Analysis</p>
        </div>

        <div class="row justify-content-center">
          <div class="col-lg-8">
            <div class="card shadow-sm border-0" style="border-radius: 12px; overflow: hidden;">
              <div class="card-body p-5">
                <form id="prediction-form" enctype="multipart/form-data">
                  <div class="mb-4 text-center">
                    <label for="image-upload" class="form-label fw-bold" style="color: #2E7D32;">Choose Leaf Image (JPG, PNG)</label>
                    <input class="form-control form-control-lg" type="file" id="image-upload" name="image" accept=".jpg, .jpeg, .png" required>
                  </div>
                  <div class="text-center">
                    <button type="submit" class="btn btn-success btn-lg px-5" style="background: linear-gradient(135deg, #2E7D32 0%, #1b5e20 100%); border: none;">
                      <i class="bi bi-search me-2"></i>Analyze with AI
                    </button>
                  </div>
                </form>

                <!-- Loading Spinner -->
                <div id="loading" class="text-center mt-4" style="display: none;">
                  <div class="spinner-border text-success" role="status">
                    <span class="visually-hidden">Loading...</span>
                  </div>
                  <p class="mt-2" style="color: #666;">Analyzing your image...</p>
                </div>

                <!-- Results Section -->
                <div id="result-container" class="mt-5" style="display: none;">
                  <div class="alert alert-success text-center">
                    <h4 class="alert-heading mb-1">Detected Condition</h4>
                    <h2 class="fw-bold mb-0" id="result-disease" style="color: #1b5e20;"></h2>
                    <p class="mb-0 mt-2">Confidence: <strong id="result-confidence"></strong>%</p>
                  </div>

                  <div class="row mt-4">
                    <div class="col-md-12 mb-3">
                      <div class="card h-100 border-0 shadow-sm" style="border-left: 4px solid #2E7D32;">
                        <div class="card-body">
                          <h5 class="card-title text-success fw-bold">Description</h5>
                          <p class="card-text" id="result-description"></p>
                        </div>
                      </div>
                    </div>
                    <div class="col-md-6 mb-3">
                      <div class="card h-100 border-0 shadow-sm" style="border-left: 4px solid #4CAF50;">
                        <div class="card-body">
                          <h5 class="card-title text-success fw-bold">Organic Treatment</h5>
                          <p class="card-text" id="result-organic"></p>
                        </div>
                      </div>
                    </div>
                    <div class="col-md-6 mb-3">
                      <div class="card h-100 border-0 shadow-sm" style="border-left: 4px solid #ff9800;">
                        <div class="card-body">
                          <h5 class="card-title text-warning fw-bold">Chemical Treatment</h5>
                          <p class="card-text" id="result-chemical"></p>
                        </div>
                      </div>
                    </div>
                    <div class="col-md-12 mb-3">
                      <div class="card h-100 border-0 shadow-sm" style="border-left: 4px solid #2196F3;">
                        <div class="card-body">
                          <h5 class="card-title text-primary fw-bold">Fertilizer Recommendation</h5>
                          <p class="card-text" id="result-fertilizer"></p>
                          <hr>
                          <p class="mb-0"><strong>NPK Values:</strong> <span id="result-npk"></span></p>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>

                <div id="error-container" class="mt-4 alert alert-danger" style="display: none;"></div>

              </div>
            </div>
          </div>
        </div>
      </div>
    </section><!-- /AI Detection Section -->
"""

script_to_append = """
  <!-- AI Logic Script -->
  <script>
    document.getElementById('prediction-form').addEventListener('submit', async (e) => {
      e.preventDefault();
      
      const fileInput = document.getElementById('image-upload');
      if (fileInput.files.length === 0) return;
      
      const formData = new FormData();
      formData.append('image', fileInput.files[0]);
      
      document.getElementById('loading').style.display = 'block';
      document.getElementById('result-container').style.display = 'none';
      document.getElementById('error-container').style.display = 'none';
      
      try {
        const response = await fetch('/api/predict', {
          method: 'POST',
          body: formData
        });
        
        const data = await response.json();
        
        if (!response.ok) {
          throw new Error(data.error || 'Something went wrong');
        }
        
        document.getElementById('result-disease').innerText = data.disease;
        document.getElementById('result-confidence').innerText = data.confidence.toFixed(2);
        
        if (data.info) {
          document.getElementById('result-description').innerText = data.info.description || 'N/A';
          document.getElementById('result-organic').innerText = data.info.organic || 'N/A';
          document.getElementById('result-chemical').innerText = data.info.chemical || 'N/A';
        } else {
          document.getElementById('result-description').innerText = 'No information available.';
          document.getElementById('result-organic').innerText = 'No information available.';
          document.getElementById('result-chemical').innerText = 'No information available.';
        }
        
        if (data.fert_info) {
          document.getElementById('result-fertilizer').innerText = data.fert_info.recommendation || 'N/A';
          document.getElementById('result-npk').innerText = data.fert_info.npk || 'N/A';
        } else {
          document.getElementById('result-fertilizer').innerText = 'No information available.';
          document.getElementById('result-npk').innerText = 'No information available.';
        }
        
        document.getElementById('result-container').style.display = 'block';
      } catch (err) {
        document.getElementById('error-container').innerText = err.message;
        document.getElementById('error-container').style.display = 'block';
      } finally {
        document.getElementById('loading').style.display = 'none';
      }
    });
  </script>
"""

# Inject section after Hero
target_str = "</section><!-- /Hero Section -->"
if target_str in content:
    content = content.replace(target_str, target_str + "\n" + ai_section)

# Inject script before closing body
body_end = "</body>"
if body_end in content:
    content = content.replace(body_end, script_to_append + "\n" + body_end)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Injected AI Detection section to index.html")
