from fastapi.testclient import TestClient
from main import app
client = TestClient(app)

def post(subject="", body=""):
    return client.post("/predict", json={"subject": subject, "body": body})

def test_health():
    assert client.get("/health").json() == {"status": "ok"}

def test_page():
    assert "Group # 11" in client.get("/").text

def test_phishing():
    assert post("Verify your account", "Your account is suspended. Verify your password now.").json()["label"] == "phishing"

def test_legitimate():
    assert post("Project meeting", "Can we move our meeting to Thursday? Thanks, Ali").json()["label"] == "legitimate"

def test_empty_and_too_long():
    assert post().status_code == 422
    assert post(body="a" * 20001).status_code == 422
