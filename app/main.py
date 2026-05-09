from flask import Flask, jsonify, render_template_string
import os
import socket
import platform
from datetime import datetime

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Hello World - AKS</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }

    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      background: #0f0f1a;
      color: #fff;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 2rem;
    }

    .badge {
      background: rgba(99,102,241,0.2);
      border: 1px solid rgba(99,102,241,0.4);
      color: #a5b4fc;
      padding: 6px 16px;
      border-radius: 999px;
      font-size: 13px;
      margin-bottom: 2rem;
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }

    .dot {
      width: 8px; height: 8px;
      background: #4ade80;
      border-radius: 50%;
      animation: pulse 2s infinite;
    }

    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.4; }
    }

    h1 {
      font-size: 3.5rem;
      font-weight: 700;
      text-align: center;
      background: linear-gradient(135deg, #fff 0%, #a5b4fc 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 1rem;
    }

    .subtitle {
      color: #6b7280;
      font-size: 1.1rem;
      text-align: center;
      margin-bottom: 3rem;
    }

    .cards {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 1rem;
      width: 100%;
      max-width: 800px;
      margin-bottom: 2rem;
    }

    .card {
      background: rgba(255,255,255,0.05);
      border: 1px solid rgba(255,255,255,0.1);
      border-radius: 16px;
      padding: 1.5rem;
      text-align: center;
      transition: all 0.2s;
    }

    .card:hover {
      background: rgba(255,255,255,0.08);
      border-color: rgba(99,102,241,0.4);
      transform: translateY(-2px);
    }

    .card-icon {
      font-size: 2rem;
      margin-bottom: 0.75rem;
    }

    .card-label {
      font-size: 12px;
      color: #6b7280;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 0.5rem;
    }

    .card-value {
      font-size: 15px;
      font-weight: 600;
      color: #e5e7eb;
      word-break: break-all;
    }

    .endpoints {
      width: 100%;
      max-width: 800px;
      background: rgba(255,255,255,0.03);
      border: 1px solid rgba(255,255,255,0.08);
      border-radius: 16px;
      padding: 1.5rem;
      margin-bottom: 2rem;
    }

    .endpoints h3 {
      font-size: 14px;
      color: #6b7280;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 1rem;
    }

    .endpoint {
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 10px 0;
      border-bottom: 1px solid rgba(255,255,255,0.05);
    }

    .endpoint:last-child { border-bottom: none; }

    .method {
      font-size: 11px;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 6px;
      background: rgba(99,102,241,0.2);
      color: #a5b4fc;
      min-width: 45px;
      text-align: center;
    }

    .ep-path {
      font-family: monospace;
      font-size: 14px;
      color: #e5e7eb;
      flex: 1;
    }

    .ep-desc {
      font-size: 13px;
      color: #6b7280;
    }

    .try-btn {
      background: rgba(99,102,241,0.2);
      border: 1px solid rgba(99,102,241,0.3);
      color: #a5b4fc;
      padding: 4px 12px;
      border-radius: 8px;
      font-size: 12px;
      cursor: pointer;
      text-decoration: none;
      transition: all 0.2s;
    }

    .try-btn:hover {
      background: rgba(99,102,241,0.35);
    }

    .footer {
      color: #374151;
      font-size: 13px;
      text-align: center;
    }

    .tag {
      display: inline-block;
      background: rgba(74,222,128,0.1);
      border: 1px solid rgba(74,222,128,0.2);
      color: #4ade80;
      padding: 3px 10px;
      border-radius: 999px;
      font-size: 12px;
      margin: 0 4px;
    }
  </style>
</head>
<body>

  <div class="badge">
    <div class="dot"></div>
    Running on Azure Kubernetes Service
  </div>

  <h1>Hello World 🚀</h1>
  <p class="subtitle">Python Flask app deployed via Azure DevOps CI/CD</p>

  <div class="cards">
    <div class="card">
      <div class="card-icon">🐍</div>
      <div class="card-label">Language</div>
      <div class="card-value">Python {{ python_version }}</div>
    </div>
    <div class="card">
      <div class="card-icon">⚡</div>
      <div class="card-label">Framework</div>
      <div class="card-value">Flask + Gunicorn</div>
    </div>
    <div class="card">
      <div class="card-icon">📦</div>
      <div class="card-label">Pod Name</div>
      <div class="card-value">{{ pod }}</div>
    </div>
    <div class="card">
      <div class="card-icon">🏷️</div>
      <div class="card-label">Version</div>
      <div class="card-value">v{{ version }}</div>
    </div>
    <div class="card">
      <div class="card-icon">🕐</div>
      <div class="card-label">Server Time</div>
      <div class="card-value">{{ time }}</div>
    </div>
    <div class="card">
      <div class="card-icon">🌍</div>
      <div class="card-label">Environment</div>
      <div class="card-value">{{ env }}</div>
    </div>
  </div>

  <div class="endpoints">
    <h3>API Endpoints</h3>
    <div class="endpoint">
      <span class="method">GET</span>
      <span class="ep-path">/</span>
      <span class="ep-desc">Home page (this UI)</span>
      <a class="try-btn" href="/">Try</a>
    </div>
    <div class="endpoint">
      <span class="method">GET</span>
      <span class="ep-path">/api</span>
      <span class="ep-desc">JSON response</span>
      <a class="try-btn" href="/api">Try</a>
    </div>
    <div class="endpoint">
      <span class="method">GET</span>
      <span class="ep-path">/health</span>
      <span class="ep-desc">Health check</span>
      <a class="try-btn" href="/health">Try</a>
    </div>
    <div class="endpoint">
      <span class="method">GET</span>
      <span class="ep-path">/info</span>
      <span class="ep-desc">System info</span>
      <a class="try-btn" href="/info">Try</a>
    </div>
  </div>

  <div class="footer">
    Deployed with
    <span class="tag">Azure DevOps</span>
    <span class="tag">AKS</span>
    <span class="tag">ACR</span>
  </div>

</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML,
        pod=socket.gethostname(),
        version="2.0.0",
        python_version=platform.python_version(),
        time=datetime.now().strftime("%H:%M:%S"),
        env=os.environ.get("ENV", "production")
    )

@app.route('/api')
def api():
    return jsonify({
        "message": "Hello World from AKS!",
        "pod": socket.gethostname(),
        "version": "2.0.0",
        "language": "Python"
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

@app.route('/info')
def info():
    return jsonify({
        "app": "hello-world",
        "version"

cat > requirements.txt << 'EOF'
flask==3.0.0
gunicorn==21.2.0
