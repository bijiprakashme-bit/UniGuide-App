/* UniGuide module interactions: AJAX for favourites, checklist, basket, RSVP, notifications, finance */
(function() {
  'use strict';
  const showToast = (window.UniGuide && window.UniGuide.showToast) ? window.UniGuide.showToast : function() {};

  function getCsrf() {
    const m = document.querySelector('meta[name="csrf-token"]');
    return m ? m.content : '';
  }

  async function postJson(url, data) {
    const resp = await fetch(url, {
      method: 'POST',
      headers: {'Content-Type': 'application/json', 'X-CSRFToken': getCsrf()},
      body: JSON.stringify(data || {})
    });
    return resp.json();
  }

  // Housing favourite toggle
  document.addEventListener('click', function(e) {
    const btn = e.target.closest('.fav-btn');
    if (!btn || !btn.dataset.url) return;
    btn.disabled = true;
    postJson(btn.dataset.url, {}).then(function(data) {
      btn.disabled = false;
      if (data.ok) {
        btn.classList.toggle('active', data.saved);
        const iconSpan = btn.querySelector('.material-symbols-outlined');
        if (iconSpan) {
          iconSpan.textContent = data.saved ? 'favorite' : 'favorite_border';
        } else {
          btn.textContent = data.saved ? 'favorite' : 'favorite_border';
        }
        showToast(data.saved ? 'Saved to favourites.' : 'Removed from favourites.');
      } else {
        showToast(data.message || 'Could not update favourite.');
      }
    }).catch(function() {
      btn.disabled = false;
      showToast('Network error.');
    });
  });

  // Checklist toggle (dashboard)
  document.addEventListener('change', function(e) {
    const cb = e.target;
    if (!cb.matches('#tasks input[type="checkbox"]') || !cb.dataset.url) return;
    cb.disabled = true;
    postJson(cb.dataset.url, {}).then(function(data) {
      cb.disabled = false;
      if (data.ok) {
        showToast(data.is_complete ? 'Task marked complete.' : 'Task marked incomplete.');
      } else {
        cb.checked = !cb.checked;
        showToast(data.message || 'Could not update task.');
      }
    }).catch(function() {
      cb.disabled = false;
      cb.checked = !cb.checked;
      showToast('Network error.');
    });
  });

  // Checklist reset
  const resetBtn = document.getElementById('resetTasks');
  if (resetBtn && resetBtn.dataset.url) {
    resetBtn.addEventListener('click', function() {
      if (!confirm('Reset all checklist tasks to incomplete?')) return;
      postJson(resetBtn.dataset.url, {}).then(function(data) {
        if (data.ok) {
          document.querySelectorAll('#tasks input[type="checkbox"]').forEach(function(cb) {
            cb.checked = false;
          });
          showToast('Checklist reset.');
        }
      });
    });
  }

  // Finance guide toggle
  document.addEventListener('change', function(e) {
    const cb = e.target;
    if (!cb.matches('.finance-toggle') || !cb.dataset.url) return;
    cb.disabled = true;
    postJson(cb.dataset.url, {}).then(function(data) {
      cb.disabled = false;
      if (data.ok) {
        showToast(data.is_complete ? 'Guide marked complete.' : 'Guide marked incomplete.');
      } else {
        cb.checked = !cb.checked;
        showToast(data.message || 'Could not update progress.');
      }
    }).catch(function() {
      cb.disabled = false;
      cb.checked = !cb.checked;
      showToast('Network error.');
    });
  });

  // Notifications mark read
  document.addEventListener('click', function(e) {
    const btn = e.target.closest('.mark-read-btn');
    if (!btn || !btn.dataset.url) return;
    postJson(btn.dataset.url, {}).then(function(data) {
      if (data.ok) {
        const item = btn.closest('.notif-item');
        if (item) item.classList.remove('unread');
        btn.remove();
        showToast('Notification marked read.');
      }
    });
  });

  // Mark all notifications read
  const markAllBtn = document.getElementById('markAllRead');
  if (markAllBtn && markAllBtn.dataset.url) {
    markAllBtn.addEventListener('click', function() {
      postJson(markAllBtn.dataset.url, {}).then(function(data) {
        if (data.ok) {
          document.querySelectorAll('.notif-item').forEach(function(i) { i.classList.remove('unread'); });
          document.querySelectorAll('.mark-read-btn').forEach(function(b) { b.remove(); });
          showToast('All notifications marked read.');
        }
      });
    });
  }

  // Global search redirect
  const searchInput = document.getElementById('globalSearch');
  if (searchInput) {
    searchInput.addEventListener('keydown', function(e) {
      if (e.key !== 'Enter') return;
      const q = e.target.value.trim();
      if (!q) return;
      const base = searchInput.dataset.searchUrl || '/search';
      window.location.assign(base + '?q=' + encodeURIComponent(q));
    });
  }

  // RSVP buttons (events)
  document.addEventListener('click', function(e) {
    const btn = e.target.closest('.rsvp-btn');
    if (!btn || !btn.dataset.url) return;
    btn.disabled = true;
    postJson(btn.dataset.url, {}).then(function(data) {
      btn.disabled = false;
      if (data.ok) {
        showToast(data.message || 'RSVP updated.');
        if (data.reload) window.location.reload();
      } else {
        showToast(data.message || 'Could not update RSVP.');
      }
    }).catch(function() {
      btn.disabled = false;
      showToast('Network error.');
    });
  });

  // Live Open-Meteo weather using browser geolocation permission
  const weatherWidget = document.getElementById('weatherWidget');
  const locateBtn = document.getElementById('locateWeatherBtn');
  if (weatherWidget && weatherWidget.dataset.weatherUrl && navigator.geolocation) {
    const iconEl = document.getElementById('weatherIcon');
    const tempEl = document.getElementById('weatherTemp');
    const summaryEl = document.getElementById('weatherSummary');
    const metaEl = document.getElementById('weatherMeta');

    function renderWeather(w) {
      if (!w) return;
      if (iconEl) iconEl.textContent = w.icon_name || w.icon || 'partly_cloudy_day';
      if (tempEl) tempEl.textContent = w.temperature || '--°C';
      if (summaryEl) summaryEl.textContent = w.summary || 'Weather unavailable';
      if (metaEl) {
        if (w.is_live) {
          let meta = 'Live · Open-Meteo (GPS)';
          if (w.wind_kmh !== null && w.wind_kmh !== undefined) meta += ' · Wind ' + w.wind_kmh + ' km/h';
          if (w.updated_at) meta += ' · ' + w.updated_at;
          metaEl.style.color = '#16834a';
          metaEl.textContent = meta;
        } else {
          metaEl.style.color = '#a0aab8';
          metaEl.textContent = w.source || 'Weather unavailable';
        }
      }
    }

    function fetchWeatherForCoords(lat, lon, manual) {
      const url = weatherWidget.dataset.weatherUrl + '?lat=' + encodeURIComponent(lat) + '&lon=' + encodeURIComponent(lon);
      fetch(url, { headers: { 'Accept': 'application/json' } })
        .then(function(r) { return r.json(); })
        .then(function(data) {
          if (data.ok && data.weather) {
            renderWeather(data.weather);
            if (manual) showToast('Updated weather for your current location.');
          } else if (manual) {
            showToast(data.message || 'Could not load weather for your location.');
          }
        })
        .catch(function() {
          if (manual) showToast('Could not fetch live weather.');
        });
    }

    function requestLocationWeather(manual) {
      if (locateBtn && manual) locateBtn.disabled = true;
      navigator.geolocation.getCurrentPosition(
        function(pos) {
          if (locateBtn) locateBtn.disabled = false;
          const lat = pos.coords.latitude;
          const lon = pos.coords.longitude;
          try {
            sessionStorage.setItem('uniguide_geo', JSON.stringify({ lat: lat, lon: lon }));
            sessionStorage.removeItem('uniguide_geo_denied');
          } catch (_) {}
          fetchWeatherForCoords(lat, lon, manual);
        },
        function() {
          if (locateBtn) locateBtn.disabled = false;
          try { sessionStorage.setItem('uniguide_geo_denied', '1'); } catch (_) {}
          if (manual) showToast('Location permission denied. Showing your profile city weather.');
        },
        { enableHighAccuracy: false, timeout: 8000, maximumAge: 600000 }
      );
    }

    // Use cached session coords if available; otherwise ask for permission once per session
    let cachedGeo = null;
    let deniedGeo = false;
    try {
      const raw = sessionStorage.getItem('uniguide_geo');
      if (raw) cachedGeo = JSON.parse(raw);
      deniedGeo = sessionStorage.getItem('uniguide_geo_denied') === '1';
    } catch (_) {}

    if (cachedGeo && typeof cachedGeo.lat === 'number' && typeof cachedGeo.lon === 'number') {
      fetchWeatherForCoords(cachedGeo.lat, cachedGeo.lon, false);
    } else if (!deniedGeo) {
      requestLocationWeather(false);
    }

    if (locateBtn) {
      locateBtn.addEventListener('click', function() {
        requestLocationWeather(true);
      });
    }
  }
})();
