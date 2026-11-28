"""UniGuide — demo-only Flask prototype.

Authentication here is a *demo*: any syntactically valid email plus a non-empty
password signs the visitor in. Passwords are never stored or logged, and no real
accounts exist. Real authentication, payments, bookings, provider verification
and a database are future integrations.
"""
from __future__ import annotations

import hmac
import os
import re
import secrets
from functools import wraps

from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

import data

# Mirrors the wireframe: an address needs something before and after one "@".
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+$")
NAME_SEPARATORS = re.compile(r"[._-]")
MAX_EMAIL_LENGTH = 254

MSG_INVALID_EMAIL = "Please enter a valid email address."
MSG_MISSING_PASSWORD = "Please enter your password."
MSG_SIGNED_IN = "Signed in successfully. Welcome to your dashboard!"
MSG_SIGNED_OUT = "You have signed out of the demo."
MSG_SESSION_EXPIRED = "Your session expired. Please try again."


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def derive_display_name(email: str) -> str:
    """Build a display name from an email's local part, as the wireframe does.

    ``jane.doe@example.com`` -> ``Jane Doe``.
    """
    local_part = email.split("@", 1)[0]
    words = [word[:1].upper() + word[1:] for word in NAME_SEPARATORS.split(local_part)]
    name = " ".join(words).strip()[:60]
    return name or "Student"


def initials_for(name: str) -> str:
    """Up to two uppercase initials for the avatar."""
    letters = "".join(part[0] for part in name.split())[:2].upper()
    return letters or "S"


def is_valid_email(email: str) -> bool:
    return bool(email) and len(email) <= MAX_EMAIL_LENGTH and bool(EMAIL_PATTERN.match(email))


def csrf_token() -> str:
    """Return the per-session CSRF token, creating it on first use."""
    token = session.get("_csrf")
    if not token:
        token = secrets.token_urlsafe(32)
        session["_csrf"] = token
    return token


def csrf_is_valid() -> bool:
    expected = session.get("_csrf", "")
    sent = request.form.get("csrf_token", "")
    return bool(expected) and hmac.compare_digest(sent, expected)


def is_logged_in() -> bool:
    return bool(session.get("student_name"))


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not is_logged_in():
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped


def nav_url(slug: str) -> str:
    if slug == "dashboard":
        return url_for("dashboard")
    return url_for("module", slug=slug)


# --------------------------------------------------------------------------- #
# Application factory
# --------------------------------------------------------------------------- #
def create_app(test_config: dict | None = None) -> Flask:
    app = Flask(__name__)
    app.config.update(
        # Set UNIGUIDE_SECRET_KEY to keep sessions valid across restarts.
        SECRET_KEY=os.environ.get("UNIGUIDE_SECRET_KEY") or secrets.token_urlsafe(32),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    if test_config:
        app.config.update(test_config)

    @app.context_processor
    def inject_template_globals():
        name = session.get("student_name", "Student")
        return {
            "csrf_token": csrf_token,
            "student_name": name,
            "initials": initials_for(name),
            "nav_items": [dict(item, url=nav_url(item["slug"])) for item in data.NAV_ITEMS],
            "secondary_nav_items": [
                dict(item, url=nav_url(item["slug"])) for item in data.SECONDARY_NAV_ITEMS
            ],
        }

    @app.after_request
    def no_cache_private_pages(response):
        # Stop the browser's back button from showing a dashboard after sign-out.
        if request.endpoint in {"dashboard", "module"}:
            response.headers["Cache-Control"] = "no-store"
        return response

    @app.get("/")
    def index():
        return redirect(url_for("dashboard" if is_logged_in() else "login"))

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "GET":
            if is_logged_in():
                return redirect(url_for("dashboard"))
            return render_template("login.html", email="", features=data.LOGIN_FEATURES)

        if not csrf_is_valid():
            session.clear()
            flash(MSG_SESSION_EXPIRED)
            return redirect(url_for("login"))

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        error = None
        if not is_valid_email(email):
            error = MSG_INVALID_EMAIL
        elif not password:
            error = MSG_MISSING_PASSWORD
        if error:
            return (
                render_template("login.html", email=email, toast=error, features=data.LOGIN_FEATURES),
                400,
            )

        # Fresh session on sign-in (avoids session fixation). The password is
        # never stored anywhere.
        session.clear()
        session["student_name"] = derive_display_name(email)
        flash(MSG_SIGNED_IN)
        return redirect(url_for("dashboard"))

    @app.post("/logout")
    def logout():
        valid = csrf_is_valid()
        session.clear()
        flash(MSG_SIGNED_OUT if valid else MSG_SESSION_EXPIRED)
        return redirect(url_for("login"))

    @app.get("/dashboard")
    @login_required
    def dashboard():
        return render_template(
            "dashboard.html",
            active="dashboard",
            page_title="Dashboard",
            weather=data.WEATHER,
            services=data.SERVICES,
            tasks=data.DASHBOARD_TASKS,
            recommendations=data.RECOMMENDATIONS,
            events=data.UPCOMING_EVENTS,
        )

    @app.get("/module/<slug>")
    @login_required
    def module(slug: str):
        module_data = data.MODULES_BY_SLUG.get(slug)
        if module_data is None:
            abort(404)
        return render_template(
            "pages/module.html",
            active=slug,
            page_title=module_data["name"],
            module=module_data,
            capability_icons=data.CAPABILITY_ICONS,
        )

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
