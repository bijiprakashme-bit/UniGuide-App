"""Tests for Google OAuth 2.0 login flow and Open-Meteo live weather service."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app import create_app  # noqa: E402
from app.config import TestingConfig  # noqa: E402
from app.extensions import db  # noqa: E402
from app.models.user import User  # noqa: E402
from app.services import weather_service  # noqa: E402


@pytest.fixture()
def app():
    application = create_app(test_config=TestingConfig)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


# --------------------------------------------------------------------------- #
# Open-Meteo Weather Service Tests
# --------------------------------------------------------------------------- #
def test_weather_returns_unavailable_in_testing_mode(app):
    with app.app_context():
        result = weather_service.get_weather_for_city('Newcastle')
        assert result['is_live'] is False
        assert result['temperature'] == '--°C'


def test_weather_parses_open_meteo_response(app, monkeypatch):
    weather_service._weather_cache.clear()
    app.config['TESTING'] = False
    sample_payload = {
        'current': {
            'temperature_2m': 11.6,
            'weather_code': 2,
            'wind_speed_10m': 14.2,
        }
    }
    with patch.object(weather_service, '_fetch_json', return_value=sample_payload):
        with app.app_context():
            result = weather_service.get_weather_for_city('Newcastle')
            assert result['is_live'] is True
            assert result['temperature'] == '12°C'
            assert 'Newcastle upon Tyne' in result['summary']
            assert 'Partly cloudy' in result['summary']
            assert result['wind_kmh'] == 14
            assert result['source'] == 'Open-Meteo (Live)'


def test_weather_handles_network_error_gracefully(app):
    weather_service._weather_cache.clear()
    app.config['TESTING'] = False
    with patch.object(weather_service, '_fetch_json', side_effect=OSError('offline')):
        with app.app_context():
            result = weather_service.get_weather_for_city('Newcastle')
            assert result['is_live'] is False
            assert result['temperature'] == '--°C'
            assert 'unavailable' in result['summary'].lower()


def test_weather_for_coords_parses_open_meteo_response(app):
    weather_service._weather_cache.clear()
    app.config['TESTING'] = False
    sample_payload = {
        'timezone': 'Europe/London',
        'current': {
            'temperature_2m': 9.4,
            'weather_code': 61,
            'wind_speed_10m': 16.0,
        },
    }
    with patch.object(weather_service, '_fetch_json', return_value=sample_payload):
        with app.app_context():
            result = weather_service.get_weather_for_coords(51.5072, -0.1276)
            assert result['is_live'] is True
            assert result['temperature'] == '9°C'
            assert 'London' in result['summary']
            assert 'Slight rain' in result['summary']
            assert result['source'] == 'Open-Meteo (Live · GPS)'


def test_weather_for_coords_rejects_out_of_range(app):
    with app.app_context():
        with pytest.raises(ValueError):
            weather_service.get_weather_for_coords(120.0, 0.0)


def test_dashboard_weather_endpoint_requires_login_and_validates(app, client):
    resp_unauth = client.get('/dashboard/weather?lat=54.97&lon=-1.61')
    assert resp_unauth.status_code == 302

    user = User(email='geo@example.com', role='student')
    user.set_password('Password123!')
    db.session.add(user)
    db.session.commit()

    client.post('/auth/login', data={'email': 'geo@example.com', 'password': 'Password123!'})
    resp_bad = client.get('/dashboard/weather?lat=999&lon=0')
    assert resp_bad.status_code == 400

    resp_ok = client.get('/dashboard/weather?lat=54.9783&lon=-1.6178')
    assert resp_ok.status_code == 200
    data = resp_ok.get_json()
    assert data['ok'] is True
    assert 'weather' in data


# --------------------------------------------------------------------------- #
# Google OAuth 2.0 Login Tests
# --------------------------------------------------------------------------- #
def test_google_login_without_credentials_shows_setup_warning(app, client):
    app.config['GOOGLE_CLIENT_ID'] = ''
    app.config['GOOGLE_CLIENT_SECRET'] = ''
    resp = client.get('/auth/google', follow_redirects=True)
    assert resp.status_code == 200
    body = resp.get_data(as_text=True)
    assert 'GOOGLE_CLIENT_ID' in body


def test_google_login_redirects_to_google_when_configured(app, client):
    app.config['GOOGLE_CLIENT_ID'] = 'test-client-id'
    app.config['GOOGLE_CLIENT_SECRET'] = 'test-client-secret'
    resp = client.get('/auth/google', follow_redirects=False)
    assert resp.status_code == 302
    loc = resp.headers['Location']
    assert loc.startswith('https://accounts.google.com/o/oauth2/v2/auth')
    assert 'client_id=test-client-id' in loc
    assert 'state=' in loc


def test_google_callback_rejects_invalid_state(app, client):
    app.config['GOOGLE_CLIENT_ID'] = 'test-client-id'
    app.config['GOOGLE_CLIENT_SECRET'] = 'test-client-secret'
    with client.session_transaction() as sess:
        sess['google_oauth_state'] = 'expected-state'

    resp = client.get('/auth/google/callback?state=wrong-state&code=abc', follow_redirects=True)
    assert resp.status_code == 200
    assert 'Invalid Google sign-in state' in resp.get_data(as_text=True)


def test_google_callback_creates_user_and_logs_in(app, client):
    app.config['GOOGLE_CLIENT_ID'] = 'test-client-id'
    app.config['GOOGLE_CLIENT_SECRET'] = 'test-client-secret'
    with client.session_transaction() as sess:
        sess['google_oauth_state'] = 'valid-state'

    token_resp = MagicMock()
    token_resp.__enter__.return_value = token_resp
    token_resp.read.return_value = json.dumps({'access_token': 'fake-access-token'}).encode('utf-8')

    userinfo_resp = MagicMock()
    userinfo_resp.__enter__.return_value = userinfo_resp
    userinfo_resp.read.return_value = json.dumps({
        'email': 'oauth.student@example.com',
        'email_verified': True,
        'name': 'OAuth Student',
    }).encode('utf-8')

    with patch('urllib.request.urlopen', side_effect=[token_resp, userinfo_resp]):
        resp = client.get('/auth/google/callback?state=valid-state&code=auth-code', follow_redirects=False)
        assert resp.status_code == 302
        assert '/dashboard' in resp.headers['Location']

    with app.app_context():
        user = User.query.filter_by(email='oauth.student@example.com').first()
        assert user is not None
        assert user.display_name == 'OAuth Student'
