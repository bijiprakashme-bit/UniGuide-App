import html
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import data  # noqa: E402
from app import create_app, derive_display_name, initials_for  # noqa: E402

TOKEN_RE = re.compile(r'name="csrf_token" value="([^"]+)"')


@pytest.fixture()
def client():
    app = create_app({"TESTING": True, "SECRET_KEY": "test-secret"})
    return app.test_client()


def get_token(client, path="/login"):
    page = client.get(path).get_data(as_text=True)
    return TOKEN_RE.search(page).group(1)


def sign_in(client, email="jane.doe@example.com", password="secret"):
    token = get_token(client)
    return client.post("/login", data={"email": email, "password": password, "csrf_token": token})


def signed_in_client(client):
    sign_in(client)
    return client


# --- login page --------------------------------------------------------------
def test_login_page_renders(client):
    response = client.get("/login")
    body = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "Welcome back" in body
    assert "css/auth.css" in body and "js/auth.js" in body


def test_root_redirects_to_login_when_signed_out(client):
    response = client.get("/")
    assert response.status_code == 302 and response.headers["Location"].endswith("/login")


# --- access control ----------------------------------------------------------
def test_dashboard_requires_login(client):
    response = client.get("/dashboard")
    assert response.status_code == 302 and response.headers["Location"].endswith("/login")


def test_module_requires_login(client):
    response = client.get("/module/housing")
    assert response.status_code == 302 and response.headers["Location"].endswith("/login")


# --- login -------------------------------------------------------------------
def test_successful_login_shows_dashboard(client):
    response = sign_in(client)
    assert response.status_code == 302 and response.headers["Location"].endswith("/dashboard")
    page = client.get("/dashboard").get_data(as_text=True)
    assert "Welcome back, Jane Doe" in page
    assert "Signed in successfully" in page
    assert ">JD<" in page


@pytest.mark.parametrize("email", ["", "not-an-email", "a b@example.com", "@example.com"])
def test_invalid_email_is_rejected(client, email):
    response = sign_in(client, email=email)
    assert response.status_code == 400
    assert "Please enter a valid email address." in response.get_data(as_text=True)
    assert client.get("/dashboard").status_code == 302


def test_empty_password_is_rejected(client):
    response = sign_in(client, password="")
    assert response.status_code == 400
    assert "Please enter your password." in response.get_data(as_text=True)
    assert client.get("/dashboard").status_code == 302


def test_login_without_csrf_token_is_rejected(client):
    response = client.post("/login", data={"email": "a@b.com", "password": "x"})
    assert response.status_code == 302
    assert client.get("/dashboard").status_code == 302


def test_password_is_not_stored_in_session(client):
    sign_in(client, password="hunter2-unique")
    with client.session_transaction() as flask_session:
        assert "hunter2-unique" not in repr(dict(flask_session))


def test_user_input_is_escaped(client):
    sign_in(client, email="<script>alert(1)</script>@example.com")
    page = client.get("/dashboard").get_data(as_text=True)
    assert "<script>alert(1)" not in page
    assert "&lt;script&gt;" in page


# --- modules -----------------------------------------------------------------
def test_dashboard_has_every_service_card_and_nav_item(client):
    page = signed_in_client(client).get("/dashboard").get_data(as_text=True)
    for item in data.NAV_ITEMS + data.SECONDARY_NAV_ITEMS:
        assert html.escape(item["name"]) in page
    for service in data.SERVICES:
        assert f'href="/module/{service["slug"]}"' in page
    assert len(data.SERVICES) == 10


@pytest.mark.parametrize("module", data.MODULES, ids=lambda m: m["slug"])
def test_every_module_page_renders_its_content(client, module):
    response = signed_in_client(client).get(f"/module/{module['slug']}")
    page = response.get_data(as_text=True)
    assert response.status_code == 200
    assert html.escape(module["name"]) in page
    assert html.escape(module["intro"]) in page
    for capability in module["capabilities"]:
        assert html.escape(capability) in page
    assert page.count('class="module-card"') == len(module["capabilities"])


def test_every_nav_link_resolves(client):
    signed_in_client(client)
    for item in data.NAV_ITEMS + data.SECONDARY_NAV_ITEMS:
        url = "/dashboard" if item["slug"] == "dashboard" else f"/module/{item['slug']}"
        assert client.get(url).status_code == 200, url


def test_unknown_module_is_404(client):
    assert signed_in_client(client).get("/module/nope").status_code == 404


def test_active_nav_item_is_marked(client):
    page = signed_in_client(client).get("/module/housing").get_data(as_text=True)
    assert 'class="nav-item active" href="/module/housing"' in page


# --- logout ------------------------------------------------------------------
def test_logout_clears_session(client):
    signed_in_client(client)
    token = get_token(client, "/dashboard")
    response = client.post("/logout", data={"csrf_token": token})
    assert response.status_code == 302 and response.headers["Location"].endswith("/login")
    assert client.get("/dashboard").status_code == 302
    assert "You have signed out of the demo." in client.get("/login").get_data(as_text=True)


def test_logout_requires_post(client):
    signed_in_client(client)
    assert client.get("/logout").status_code == 405


def test_logout_without_csrf_does_not_leave_session(client):
    signed_in_client(client)
    client.post("/logout", data={})
    assert client.get("/dashboard").status_code == 302


# --- helpers -----------------------------------------------------------------
@pytest.mark.parametrize(
    "email,name,initials",
    [
        ("jane.doe@example.com", "Jane Doe", "JD"),
        ("gokul_s-kumar@uni.ac.uk", "Gokul S Kumar", "GS"),
        ("alex@example.com", "Alex", "A"),
    ],
)
def test_name_and_initials(email, name, initials):
    assert derive_display_name(email) == name
    assert initials_for(name) == initials
