from flask import Flask, jsonify, request
from prometheus_client import Counter, generate_latest

app = Flask(__name__)

requests_total = Counter(
    'portal_requests_total',
    'Portal requests',
    ['endpoint']
)

materials = [
    {"id": 1, "title": "1-дәріс. DevOps", "type": "дәріс"},
    {"id": 2, "title": "Docker тапсырмасы", "type": "тапсырма"}
]

@app.get("/")
def home():
    return jsonify({"portal": "Оқу материалдары"})

@app.get("/health")
def health():
    requests_total.labels("health").inc()
    return jsonify({"status": "ok"})

@app.get("/api/materials")
def get_materials():
    requests_total.labels("materials").inc()
    return jsonify(materials)

@app.post("/api/materials")
def add_material():
    data = request.get_json(silent=True) or {}
    if not data.get("title"):
        return jsonify({"error": "title міндетті"}), 400
    material = {
        "id": len(materials) + 1,
        "title": data["title"],
        "type": data.get("type", "дәріс")
    }
    materials.append(material)
    return jsonify(material), 201

@app.get("/metrics")
def metrics():
    return generate_latest(), 200, {
        "Content-Type": "text/plain"
    }
