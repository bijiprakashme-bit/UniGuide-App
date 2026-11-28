"""Live weather service using the free, open-source Open-Meteo API (no API key required)."""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from typing import Any, Dict, Optional, Tuple

from flask import current_app

# Fast coordinate lookup for common UK student cities (avoids an extra geocoding hop).
UK_CITY_COORDS: Dict[str, Tuple[float, float, str]] = {
    'newcastle': (54.9783, -1.6178, 'Newcastle upon Tyne'),
    'newcastle upon tyne': (54.9783, -1.6178, 'Newcastle upon Tyne'),
    'durham': (54.7753, -1.5849, 'Durham'),
    'sunderland': (54.9069, -1.3838, 'Sunderland'),
    'london': (51.5072, -0.1276, 'London'),
    'manchester': (53.4808, -2.2426, 'Manchester'),
    'edinburgh': (55.9533, -3.1883, 'Edinburgh'),
    'birmingham': (52.4862, -1.8904, 'Birmingham'),
    'leeds': (53.8008, -1.5491, 'Leeds'),
    'glasgow': (55.8642, -4.2518, 'Glasgow'),
    'bristol': (51.4545, -2.5879, 'Bristol'),
    'liverpool': (53.4084, -2.9916, 'Liverpool'),
    'sheffield': (53.3811, -1.4701, 'Sheffield'),
    'oxford': (51.7520, -1.2577, 'Oxford'),
    'cambridge': (52.2053, 0.1218, 'Cambridge'),
    'nottingham': (52.9548, -1.1581, 'Nottingham'),
}

# WMO Weather interpretation codes -> (material_symbol, label)
WMO_CODES: Dict[int, Tuple[str, str]] = {
    0: ('wb_sunny', 'Clear sky'),
    1: ('partly_cloudy_day', 'Mainly clear'),
    2: ('partly_cloudy_day', 'Partly cloudy'),
    3: ('cloud', 'Overcast'),
    45: ('foggy', 'Fog'),
    48: ('foggy', 'Depositing rime fog'),
    51: ('rainy', 'Light drizzle'),
    53: ('rainy', 'Moderate drizzle'),
    55: ('rainy', 'Dense drizzle'),
    56: ('rainy', 'Freezing drizzle'),
    57: ('rainy', 'Dense freezing drizzle'),
    61: ('rainy', 'Slight rain'),
    63: ('rainy', 'Moderate rain'),
    65: ('rainy', 'Heavy rain'),
    66: ('rainy', 'Freezing rain'),
    67: ('rainy', 'Heavy freezing rain'),
    71: ('ac_unit', 'Slight snow'),
    73: ('ac_unit', 'Moderate snow'),
    75: ('ac_unit', 'Heavy snow'),
    77: ('ac_unit', 'Snow grains'),
    80: ('rainy', 'Slight rain showers'),
    81: ('rainy', 'Moderate rain showers'),
    82: ('thunderstorm', 'Violent rain showers'),
    85: ('ac_unit', 'Slight snow showers'),
    86: ('ac_unit', 'Heavy snow showers'),
    95: ('thunderstorm', 'Thunderstorm'),
    96: ('thunderstorm', 'Thunderstorm with hail'),
    99: ('thunderstorm', 'Thunderstorm with heavy hail'),
}

_CACHE_TTL_SECONDS = 600  # 10 minutes
_weather_cache: Dict[str, Tuple[float, Dict[str, Any]]] = {}


def _fetch_json(url: str, timeout: float = 4.0) -> Dict[str, Any]:
    req = urllib.request.Request(url, headers={'User-Agent': 'UniGuide/1.0'})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode('utf-8'))


def _resolve_city_coords(city: str) -> Optional[Tuple[float, float, str]]:
    clean = (city or 'Newcastle').strip()
    key = clean.lower()
    if key in UK_CITY_COORDS:
        return UK_CITY_COORDS[key]

    # Fallback to Open-Meteo Geocoding API for custom cities
    geo_url = (
        'https://geocoding-api.open-meteo.com/v1/search?'
        + urllib.parse.urlencode({'name': clean, 'count': 1, 'language': 'en', 'format': 'json'})
    )
    data = _fetch_json(geo_url, timeout=3.5)
    results = data.get('results') or []
    if not results:
        return None
    top = results[0]
    return (float(top['latitude']), float(top['longitude']), top.get('name', clean))


def get_weather_for_city(city: Optional[str] = 'Newcastle') -> Dict[str, Any]:
    """Return live weather from Open-Meteo, or an honest unavailable state if offline/testing."""
    city_name = (city or 'Newcastle').strip() or 'Newcastle'

    # Avoid external network calls during automated pytest runs
    if current_app and current_app.config.get('TESTING'):
        return {
            'is_live': False,
            'icon': 'partly_cloudy_day',
            'icon_name': 'partly_cloudy_day',
            'temperature': '--°C',
            'summary': f'{city_name} · Weather unavailable in test mode',
            'wind_kmh': None,
            'source': 'Open-Meteo (disabled in tests)',
            'updated_at': None,
        }

    cache_key = city_name.lower()
    now_ts = time.time()
    cached = _weather_cache.get(cache_key)
    if cached and (now_ts - cached[0]) < _CACHE_TTL_SECONDS:
        return cached[1]

    try:
        coords = _resolve_city_coords(city_name)
        if not coords:
            coords = UK_CITY_COORDS['newcastle']

        lat, lon, display_city = coords
        forecast_url = (
            'https://api.open-meteo.com/v1/forecast?'
            + urllib.parse.urlencode({
                'latitude': lat,
                'longitude': lon,
                'current': 'temperature_2m,weather_code,wind_speed_10m',
                'timezone': 'Europe/London',
            })
        )
        payload = _fetch_json(forecast_url, timeout=4.0)
        current = payload.get('current') or {}
        temp = current.get('temperature_2m')
        code = int(current.get('weather_code', 2))
        wind = current.get('wind_speed_10m')

        icon_name, condition = WMO_CODES.get(code, ('partly_cloudy_day', 'Partly cloudy'))
        temp_str = f'{round(float(temp))}°C' if temp is not None else '--°C'
        updated_str = datetime.now().strftime('%H:%M')

        result: Dict[str, Any] = {
            'is_live': True,
            'icon': icon_name,
            'icon_name': icon_name,
            'temperature': temp_str,
            'summary': f'{display_city} · {condition}',
            'wind_kmh': round(float(wind)) if wind is not None else None,
            'source': 'Open-Meteo (Live)',
            'updated_at': updated_str,
        }
        _weather_cache[cache_key] = (now_ts, result)
        return result
    except Exception:
        return {
            'is_live': False,
            'icon': 'cloud_off',
            'icon_name': 'cloud_off',
            'temperature': '--°C',
            'summary': f'{city_name} · Live weather unavailable',
            'wind_kmh': None,
            'source': 'Open-Meteo (unreachable)',
            'updated_at': None,
        }


def get_weather_for_coords(lat: float, lon: float) -> Dict[str, Any]:
    """Return live weather from Open-Meteo for exact GPS coordinates."""
    if not (-90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0):
        raise ValueError('Coordinates out of valid range.')

    if current_app and current_app.config.get('TESTING'):
        return {
            'is_live': False,
            'icon': 'partly_cloudy_day',
            'icon_name': 'partly_cloudy_day',
            'temperature': '--°C',
            'summary': 'Your location · Weather unavailable in test mode',
            'wind_kmh': None,
            'source': 'Open-Meteo (disabled in tests)',
            'updated_at': None,
        }

    cache_key = f'coords:{round(lat, 2)}:{round(lon, 2)}'
    now_ts = time.time()
    cached = _weather_cache.get(cache_key)
    if cached and (now_ts - cached[0]) < _CACHE_TTL_SECONDS:
        return cached[1]

    try:
        forecast_url = (
            'https://api.open-meteo.com/v1/forecast?'
            + urllib.parse.urlencode({
                'latitude': round(lat, 4),
                'longitude': round(lon, 4),
                'current': 'temperature_2m,weather_code,wind_speed_10m',
                'timezone': 'auto',
            })
        )
        payload = _fetch_json(forecast_url, timeout=4.0)
        current = payload.get('current') or {}
        temp = current.get('temperature_2m')
        code = int(current.get('weather_code', 2))
        wind = current.get('wind_speed_10m')

        icon_name, condition = WMO_CODES.get(code, ('partly_cloudy_day', 'Partly cloudy'))
        temp_str = f'{round(float(temp))}°C' if temp is not None else '--°C'
        updated_str = datetime.now().strftime('%H:%M')

        tz = (payload.get('timezone') or '').strip()
        tz_city = tz.split('/')[-1].replace('_', ' ') if '/' in tz else ''
        location_label = f'Your location ({tz_city})' if tz_city else 'Your location'

        result: Dict[str, Any] = {
            'is_live': True,
            'icon': icon_name,
            'icon_name': icon_name,
            'temperature': temp_str,
            'summary': f'{location_label} · {condition}',
            'wind_kmh': round(float(wind)) if wind is not None else None,
            'source': 'Open-Meteo (Live · GPS)',
            'updated_at': updated_str,
        }
        _weather_cache[cache_key] = (now_ts, result)
        return result
    except Exception:
        return {
            'is_live': False,
            'icon': 'cloud_off',
            'icon_name': 'cloud_off',
            'temperature': '--°C',
            'summary': 'Your location · Live weather unavailable',
            'wind_kmh': None,
            'source': 'Open-Meteo (unreachable)',
            'updated_at': None,
        }
