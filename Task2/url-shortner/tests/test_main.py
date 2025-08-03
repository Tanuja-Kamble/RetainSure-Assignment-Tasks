import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


import pytest
from app.main import app, store

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    response = client.post("/api/shorten", json={"url": "https://example.com"})
    assert response.status_code == 201

def test_invalid_url(client):
    response = client.post("/api/shorten", json={"url": "not-a-valid-url"})
    assert response.status_code == 400

def test_missing_url(client):
    response = client.post("/api/shorten", json={})
    assert response.status_code == 400

def test_redirect_and_stats(client):
    res = client.post("/api/shorten", json={"url": "https://example.com"})
    data = res.get_json()
    short_code = data["short_code"]

    res = client.get(f"/{short_code}", follow_redirects=False)
    assert res.status_code == 302

    stats = client.get(f"/api/stats/{short_code}").get_json()
    assert stats["url"] == "https://example.com"
    assert stats["clicks"] == 1

def test_not_found(client):
    response = client.get("/api/stats/invalidcode")
    assert response.status_code == 404
