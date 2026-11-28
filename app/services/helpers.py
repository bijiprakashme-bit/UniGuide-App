"""Shared blueprint helpers: slug generation, JSON negotiation, safe redirects."""
import re
from urllib.parse import urlparse
from flask import request


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    s = re.sub(r'[^a-z0-9]+', '-', (text or '').lower().strip())
    return s.strip('-') or 'item'


def unique_slug(model, title: str) -> str:
    """Generate a unique slug for a SQLAlchemy model with a `slug` column."""
    base = slugify(title)
    candidate = base
    counter = 1
    while model.query.filter_by(slug=candidate).first() is not None:
        counter += 1
        candidate = f'{base}-{counter}'
    return candidate


def wants_json() -> bool:
    """Return True if the client expects a JSON response."""
    if request.is_json:
        return True
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return True
    accept = request.headers.get('Accept', '')
    if 'application/json' in accept and 'text/html' not in accept:
        return True
    return request.args.get('format') == 'json'


def is_safe_url(target: str) -> bool:
    """Verify redirect target is a relative local path (prevents open redirect)."""
    if not target:
        return False
    parsed = urlparse(target)
    return not parsed.scheme and not parsed.netloc and target.startswith('/')
