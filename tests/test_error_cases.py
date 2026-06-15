import pytest


# ── 404 Not Found ─────────────────────────────────────────────────────────────

@pytest.mark.parametrize("endpoint", [
    "/posts/9999",
    "/users/9999",
    "/posts/0",
    "/users/-1",
])
def test_nonexistent_resource_returns_404(api_session, base_url, endpoint):
    response = api_session.get(f"{base_url}{endpoint}")
    assert response.status_code == 404

def test_404_response_body_is_empty_object(api_session, base_url):
    """JSONPlaceholder returns {} for 404s — real APIs often return error JSON."""
    response = api_session.get(f"{base_url}/posts/9999")
    assert response.json() == {}


# ── POST with missing/incomplete payload ──────────────────────────────────────

def test_post_with_empty_payload_still_returns_201(api_session, base_url):
    """
    JSONPlaceholder accepts any payload and returns 201.
    In a real API you'd assert 400 here — this test documents the API's behavior.
    """
    response = api_session.post(f"{base_url}/posts", json={})
    assert response.status_code == 201

def test_post_response_always_has_id(api_session, base_url):
    """Even an empty POST gets assigned an id by the server."""
    response = api_session.post(f"{base_url}/posts", json={})
    assert "id" in response.json()


# ── Response headers on every method ─────────────────────────────────────────

@pytest.mark.parametrize("method, endpoint, payload", [
    ("GET",    "/posts/1",  None),
    ("POST",   "/posts",    {"title": "t", "body": "b", "userId": 1}),
    ("PUT",    "/posts/1",  {"title": "t", "body": "b", "userId": 1}),
    ("DELETE", "/posts/1",  None),
])
def test_content_type_json_on_all_methods(api_session, base_url, method, endpoint, payload):
    """Every endpoint should respond with application/json regardless of method."""
    request_fn = getattr(api_session, method.lower())
    kwargs = {"json": payload} if payload else {}
    response = request_fn(f"{base_url}{endpoint}", **kwargs)
    assert "application/json" in response.headers["Content-Type"]


# ── Response time sanity check ────────────────────────────────────────────────

def test_response_time_under_threshold(api_session, base_url):
    """A public API should respond within 5 seconds — catch obvious network issues."""
    response = api_session.get(f"{base_url}/posts")
    assert response.elapsed.total_seconds() < 5.0
