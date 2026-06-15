import pytest


# ── GET /posts ────────────────────────────────────────────────────────────────

class TestGetAllPosts:
    @pytest.mark.smoke
    def test_status_code(self, api_session, base_url):
        response = api_session.get(f"{base_url}/posts")
        assert response.status_code == 200

    def test_content_type_header(self, api_session, base_url):
        response = api_session.get(f"{base_url}/posts")
        assert "application/json" in response.headers["Content-Type"]

    def test_returns_list(self, api_session, base_url):
        response = api_session.get(f"{base_url}/posts")
        data = response.json()
        assert isinstance(data, list)

    def test_returns_100_posts(self, api_session, base_url):
        response = api_session.get(f"{base_url}/posts")
        assert len(response.json()) == 100

    def test_post_object_has_required_fields(self, api_session, base_url):
        post = api_session.get(f"{base_url}/posts").json()[0]
        assert "id" in post
        assert "title" in post
        assert "body" in post
        assert "userId" in post


# ── GET /posts/{id} — data-driven with parametrize ───────────────────────────

# pytest runs this test once for each tuple: (post_id, expected_status)
@pytest.mark.parametrize("post_id, expected_status", [
    (1,   200),   # valid post
    (50,  200),   # valid post, mid-range id
    (100, 200),   # valid post, last id
    (101, 404),   # out of range → 404
    (999, 404),   # clearly invalid → 404
])
def test_get_single_post(api_session, base_url, post_id, expected_status):
    response = api_session.get(f"{base_url}/posts/{post_id}")
    assert response.status_code == expected_status


def test_get_single_post_body_fields(api_session, base_url):
    response = api_session.get(f"{base_url}/posts/1")
    post = response.json()
    assert post["id"] == 1
    assert isinstance(post["title"], str)
    assert len(post["title"]) > 0
    assert isinstance(post["body"], str)
    assert isinstance(post["userId"], int)


# ── POST /posts ───────────────────────────────────────────────────────────────

class TestCreatePost:
    @pytest.mark.smoke
    def test_status_code(self, api_session, base_url):
        payload = {"title": "Test Post", "body": "Hello world", "userId": 1}
        response = api_session.post(f"{base_url}/posts", json=payload)
        # JSONPlaceholder returns 201 Created for successful POST
        assert response.status_code == 201

    def test_response_contains_new_id(self, api_session, base_url):
        payload = {"title": "Test Post", "body": "Hello world", "userId": 1}
        response = api_session.post(f"{base_url}/posts", json=payload)
        data = response.json()
        assert "id" in data
        assert isinstance(data["id"], int)

    def test_response_echoes_payload(self, api_session, base_url):
        payload = {"title": "My Title", "body": "My Body", "userId": 7}
        response = api_session.post(f"{base_url}/posts", json=payload)
        data = response.json()
        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
        assert data["userId"] == payload["userId"]

    def test_content_type_header(self, api_session, base_url):
        payload = {"title": "T", "body": "B", "userId": 1}
        response = api_session.post(f"{base_url}/posts", json=payload)
        assert "application/json" in response.headers["Content-Type"]


# ── PUT /posts/{id} ───────────────────────────────────────────────────────────

class TestUpdatePost:
    @pytest.mark.smoke
    def test_status_code(self, api_session, base_url):
        payload = {"id": 1, "title": "Updated Title", "body": "Updated body", "userId": 1}
        response = api_session.put(f"{base_url}/posts/1", json=payload)
        assert response.status_code == 200

    def test_response_reflects_update(self, api_session, base_url):
        payload = {"id": 1, "title": "Updated Title", "body": "Updated body", "userId": 1}
        response = api_session.put(f"{base_url}/posts/1", json=payload)
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["body"] == "Updated body"


# ── DELETE /posts/{id} ────────────────────────────────────────────────────────

class TestDeletePost:
    @pytest.mark.smoke
    def test_status_code(self, api_session, base_url):
        response = api_session.delete(f"{base_url}/posts/1")
        # JSONPlaceholder returns 200 OK for DELETE (not 204) — real APIs vary
        assert response.status_code == 200

    def test_response_body_is_empty_object(self, api_session, base_url):
        response = api_session.delete(f"{base_url}/posts/1")
        assert response.json() == {}


# ── PATCH /posts/{id} ─────────────────────────────────────────────────────────

class TestPatchPost:
    @pytest.mark.smoke
    def test_status_code(self, api_session, base_url):
        response = api_session.patch(f"{base_url}/posts/1", json={"title": "Patched Title"})
        assert response.status_code == 200

    def test_response_reflects_patch(self, api_session, base_url):
        response = api_session.patch(f"{base_url}/posts/1", json={"title": "Patched Title"})
        assert response.json()["title"] == "Patched Title"

    def test_partial_payload_accepted(self, api_session, base_url):
        # PATCH only needs the fields you want to change, unlike PUT
        response = api_session.patch(f"{base_url}/posts/1", json={"title": "Only Title Changed"})
        data = response.json()
        assert data["title"] == "Only Title Changed"
        assert "body" in data

    def test_content_type_header(self, api_session, base_url):
        response = api_session.patch(f"{base_url}/posts/1", json={"title": "T"})
        assert "application/json" in response.headers["Content-Type"]


# ── GET /posts?userId={id} — query parameter filtering ───────────────────────

class TestFilterPosts:
    @pytest.mark.smoke
    def test_filter_by_user_id_status(self, api_session, base_url):
        response = api_session.get(f"{base_url}/posts", params={"userId": 1})
        assert response.status_code == 200

    def test_filter_returns_only_matching_posts(self, api_session, base_url):
        posts = api_session.get(f"{base_url}/posts", params={"userId": 1}).json()
        assert len(posts) > 0
        for post in posts:
            assert post["userId"] == 1

    def test_filter_returns_subset_of_all(self, api_session, base_url):
        all_posts = api_session.get(f"{base_url}/posts").json()
        filtered = api_session.get(f"{base_url}/posts", params={"userId": 1}).json()
        assert len(filtered) < len(all_posts)

    @pytest.mark.parametrize("user_id", [1, 2, 3])
    def test_filter_different_users(self, api_session, base_url, user_id):
        posts = api_session.get(f"{base_url}/posts", params={"userId": user_id}).json()
        assert all(p["userId"] == user_id for p in posts)
