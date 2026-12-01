import os
import socket
from datetime import datetime

from flask import Flask

app = Flask(__name__)

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Hello from Docker</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background: #0f172a; color: #e2e8f0;
           display: grid; place-items: center; height: 100vh; margin: 0; }}
    .card {{ background: #1e293b; padding: 2.5rem 3rem; border-radius: 16px;
             box-shadow: 0 10px 30px rgba(0,0,0,.4); text-align: center; }}
    code {{ background: #0f172a; padding: .2rem .5rem; border-radius: 6px; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>Hello from Docker 🐳</h1>
    <p>Container hostname: <code>{hostname}</code></p>
    <p>Server time: <code>{time}</code></p>
  </div>
</body>
</html>
"""


@app.get("/")
def index():
    return PAGE.format(
        hostname=socket.gethostname(),
        time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    )


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
