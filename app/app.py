import math
import os
import socket
import time

from flask import Flask, jsonify, request

app = Flask(__name__)

POD_NAME = socket.gethostname()
APP_VERSION = os.getenv("APP_VERSION", "v1")
APP_MESSAGE = os.getenv("APP_MESSAGE", "Hola desde Kubernetes")
visitas = 0

PAGE = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Taller GitOps - Argo CD</title>
<style>
  body {{ font-family: Segoe UI, Arial, sans-serif; background:#0f172a; color:#e2e8f0;
         display:flex; justify-content:center; padding-top:60px; }}
  .card {{ background:#1e293b; border-radius:12px; padding:32px 40px; width:520px;
          box-shadow:0 10px 30px rgba(0,0,0,.4); }}
  h1 {{ margin-top:0; color:#38bdf8; font-size:24px; }}
  .row {{ margin:10px 0; }}
  .label {{ color:#94a3b8; }}
  .pod {{ font-family:Consolas, monospace; color:#facc15; }}
  button {{ background:#38bdf8; border:none; padding:10px 18px; border-radius:8px;
           font-weight:bold; cursor:pointer; margin-top:16px; }}
  #resultado {{ margin-top:12px; color:#4ade80; font-family:Consolas, monospace; }}
</style>
</head>
<body>
<div class="card">
  <h1>{message}</h1>
  <div class="row"><span class="label">Versi&oacute;n:</span> {version}</div>
  <div class="row"><span class="label">Atendido por el Pod:</span> <span class="pod">{pod}</span></div>
  <div class="row"><span class="label">Visitas a este Pod:</span> {visitas}</div>
  <p class="label">Recarga la p&aacute;gina (Ctrl+F5) para ver c&oacute;mo el Service reparte las peticiones entre Pods.</p>
  <button onclick="cargar()">Generar carga de CPU (10 s)</button>
  <div id="resultado"></div>
</div>
<script>
function cargar() {{
  document.getElementById('resultado').textContent = 'Generando carga...';
  fetch('/stress?seconds=10').then(r => r.json()).then(d => {{
    document.getElementById('resultado').textContent =
      'Listo: ' + d.iteraciones + ' iteraciones en el Pod ' + d.pod;
  }});
}}
</script>
</body>
</html>"""


@app.route("/")
def index():
    global visitas
    visitas += 1
    return PAGE.format(message=APP_MESSAGE, version=APP_VERSION, pod=POD_NAME, visitas=visitas)


@app.route("/stress")
def stress():
    """Consume CPU durante N segundos (máx. 30) para disparar el HPA."""
    seconds = min(float(request.args.get("seconds", 1)), 30)
    fin = time.time() + seconds
    iteraciones = 0
    while time.time() < fin:
        math.sqrt(iteraciones * 3.14159)
        iteraciones += 1
    return jsonify(pod=POD_NAME, segundos=seconds, iteraciones=iteraciones)


@app.route("/health")
def health():
    return jsonify(status="ok", pod=POD_NAME, version=APP_VERSION)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
