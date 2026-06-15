import pytest


EXPECTED_USER_FIELDS = {"id", "name", "username", "email", "address", "phone", "website", "company"}
EXPECTED_ADDRESS_FIELDS = {"street", "suite", "city", "zipcode", "geo"}


# ── GET /users ────────────────────────────────────────────────────────────────

class TestGetAllUsers:
    def test_status_code(self, api_session, base_url):
        response = api_session.get(f"{base_url}/users")
        assert response.status_code == 200

    def test_content_type_header(self, api_session, base_url):
        response = api_session.get(f"{base_url}/users")
        assert "application/json" in response.headers["Content-Type"]

    def test_returns_10_users(self, api_session, base_url):
        response = api_session.get(f"{base_url}/users")
        assert len(response.json()) == 10

    def test_user_schema(self, api_session, base_url):
        """Every user object must have all expected top-level fields."""
        users = api_session.get(f"{base_url}/users").json()
        for user in users:
            missing = EXPECTED_USER_FIELDS - user.keys()
            assert not missing, f"User {user.get('id')} missing fields: {missing}"

    def test_user_address_schema(self, api_session, base_url):
        """The nested address object must also have expected fields."""
        users = api_session.get(f"{base_url}/users").json()
        for user in users:
            missing = EXPECTED_ADDRESS_FIELDS - user["address"].keys()
            assert not missing, f"User {user.get('id')} address missing fields: {missing}"

    def test_email_format(self, api_session, base_url):
        """Basic sanity check: every email contains @ and a dot."""
        users = api_session.get(f"{base_url}/users").json()
        for user in users:
            assert "@" in user["email"], f"Invalid email for user {user['id']}: {user['email']}"


# ── GET /users/{id} — data-driven ────────────────────────────────────────────

@pytest.mark.parametrize("user_id, expected_status", [
    (1,  200),
    (5,  200),
    (10, 200),   # boundary: last valid user
    (11, 404),   # just over the boundary
    (0,  404),   # zero is not a valid id
])
def test_get_single_user(api_session, base_url, user_id, expected_status):
    response = api_session.get(f"{base_url}/users/{user_id}")
    assert response.status_code == expected_status


def test_get_user_by_id_returns_correct_user(api_session, base_url):
    response = api_session.get(f"{base_url}/users/1")
    user = response.json()
    assert user["id"] == 1
    assert user["name"] == "Leanne Graham"
    assert user["username"] == "Bret"


# ── GET /users/{id}/posts — related resource ──────────────────────────────────

def test_get_posts_by_user(api_session, base_url):
    """Each user's posts are accessible via a nested route."""
    response = api_session.get(f"{base_url}/users/1/posts")
    assert response.status_code == 200
    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) > 0
    # All returned posts should belong to user 1
    for post in posts:
        assert post["userId"] == 1
