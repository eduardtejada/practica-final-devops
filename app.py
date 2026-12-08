from flask import Flask, render_template_string
import os
import socket

app = Flask(__name__)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Práctica Final DevOps - Hola Mundo</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0f172a, #1e3a8a);
            color: #f8fafc;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        .card {
            background: rgba(255, 255, 255, 0.08);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.18);
            border-radius: 16px;
            padding: 40px 48px;
            max-width: 560px;
            width: 100%;
            text-align: center;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.35);
        }
        .badge {
            display: inline-block;
            background: #10b981;
            color: #0f172a;
            font-weight: 700;
            font-size: 0.8rem;
            padding: 6px 14px;
            border-radius: 999px;
            margin-bottom: 18px;
            letter-spacing: 0.5px;
        }
        h1 { font-size: 2.4rem; margin-bottom: 12px; }
        p { color: #cbd5e1; line-height: 1.6; margin-bottom: 20px; }
        .meta {
            background: rgba(15, 23, 42, 0.55);
            border-radius: 10px;
            padding: 14px;
            font-size: 0.9rem;
            color: #93c5fd;
            line-height: 1.6;
        }
        .student {
            margin-bottom: 16px;
            font-size: 1.05rem;
            color: #e2e8f0;
        }
        .student span {
            color: #38bdf8;
            font-weight: 700;
        }
    </style>
</head>
<body>
    <div class="card">
        <div class="badge">PRÁCTICA FINAL DEVOPS &bull; CI/CD</div>
        <h1>¡Hola Mundo!</h1>
        <p>Aplicación web en Python (Flask) con pruebas unitarias, Docker y despliegue automático mediante GitHub Actions.</p>
        <div class="student">
            Estudiante: <span>Eduard Tejada</span> &bull; Matrícula: <span>2025-1162</span>
        </div>
        <div class="meta">
            Contenedor / Host: <strong>{{ hostname }}</strong>
        </div>
    </div>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE, hostname=socket.gethostname())


@app.route("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
