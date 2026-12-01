import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.fixture(scope="module")
def seeded_client():
    # The FastAPI startup event will seed the DB automatically
    return client

def test_list_schemes(seeded_client):
    response = seeded_client.get('/api/schemes')
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    first = data[0]
    for field in ["id", "name", "description", "source_url"]:
        assert field in first

def test_scheme_detail(seeded_client):
    list_resp = seeded_client.get('/api/schemes')
    scheme_id = list_resp.json()[0]["id"]
    resp = seeded_client.get(f'/api/schemes/{scheme_id}')
    assert resp.status_code == 200
    scheme = resp.json()
    assert scheme["id"] == scheme_id
    assert "name" in scheme

def test_chat_generic_intent(seeded_client):
    payload = {
        "message": "Tell me about PM Kisan",
        "language": "en",
        "conversation_id": "test-conv-1",
        "context_scheme_id": None,
    }
    resp = seeded_client.post('/api/chat', json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["intent"] in ["scheme_search", "scheme_info", "general"]
    # The reply should contain the scheme name (case‑insensitive)
    assert "PM" in data["reply"]
    assert data["schemes"] is not None

def test_chat_followup_context(seeded_client):
    # First ask about a scheme to set context
    payload1 = {
        "message": "Tell me about PM Kisan",
        "language": "en",
        "conversation_id": "test-conv-2",
        "context_scheme_id": None,
    }
    seeded_client.post('/api/chat', json=payload1)
    # Follow‑up asking for documents without naming the scheme
    payload2 = {
        "message": "What documents are required?",
        "language": "en",
        "conversation_id": "test-conv-2",
        "context_scheme_id": None,
    }
    resp = seeded_client.post('/api/chat', json=payload2)
    assert resp.status_code == 200
    data = resp.json()
    assert data["intent"] == "documents"
    assert data["reply"]
    assert data["schemes"] is not None
