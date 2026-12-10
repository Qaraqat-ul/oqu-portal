from app.main import app

client = app.test_client()

def test_health():
    assert client.get("/health").status_code == 200

def test_list_materials():
    assert client.get("/api/materials").status_code == 200

def test_add_material():
    response = client.post("/api/materials", json={"title": "DevOps"})
    assert response.status_code == 201

def test_add_material_requires_title():
    assert client.post("/api/materials", json={}).status_code == 400

def test_metrics():
    assert client.get("/metrics").status_code == 200
