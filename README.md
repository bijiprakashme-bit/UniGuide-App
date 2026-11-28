# UniGuide (Flask prototype)

The single-file UniGuide wireframe, refactored into a Flask/Jinja project with reusable components, static CSS and JavaScript, and real routes. It is a **demo-only prototype**: there is no database, no real authentication and no live integrations.

## Run it locally

Note : python 3.11.9 version has been used to develop
Requires Python 3.10+ .

```bash
cd uniguide
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py                      # or: flask --app app run
```

Open <http://127.0.0.1:5000>. Sign in with any valid email (e.g. `jane.doe@example.com`) and any non-empty password.

Optional environment variables:

| Variable | Purpose |
| --- | --- |
| `UNIGUIDE_SECRET_KEY` | Signs the session cookie. If unset, a random key is generated on each start, so you are signed out whenever the server restarts. |
| `FLASK_DEBUG=1` | Enables the debugger and auto-reload when using `python app.py`. |

## Run the tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## Project structure

```text
uniguide/
├── app.py                  Routes, session handling, CSRF, helpers (create_app factory)
├── data.py                 Navigation, module descriptions/capabilities, dashboard content
├── requirements.txt        Flask
├── requirements-dev.txt    Adds pytest
├── templates/
│   ├── base.html           <head>, stylesheet/script slots, toast
│   ├── login.html          Login page (extends base)
│   ├── dashboard.html      Dashboard shell: sidebar + topbar + content (extends base)
│   ├── components/
│   │   ├── _brand.html            Logo / wordmark
│   │   ├── _login_panel.html      Left promotional panel
│   │   ├── _login_form.html       Sign-in form
│   │   ├── _toast.html            Toast element (+ server-sent message)
│   │   ├── _sidebar.html          Primary + lower navigation, sign-out form
│   │   ├── _topbar.html           Menu button, search, notifications, user
│   │   ├── _welcome.html          Welcome heading + weather summary
│   │   ├── _hero.html             Hero banner
│   │   ├── _service_grid.html     "Get started" shortcut cards
│   │   ├── _dashboard_panels.html To-do list, recommendations, events
│   │   └── _module_cards.html     Capability cards
│   └── pages/module.html   Module page (extends dashboard.html)
├── static/
│   ├── css/  main.css (shared) · auth.css (login) · dashboard.css (dashboard + modules)
│   └── js/   main.js (toast) · auth.js (login) · dashboard.js (dashboard + modules)
└── tests/test_routes.py
```

## Routes

| Route | Method | Notes |
| --- | --- | --- |
| `/` | GET | Redirects to the dashboard or the login page |
| `/login` | GET, POST | Demo sign-in |
| `/logout` | POST | Clears the session |
| `/dashboard` | GET | Requires sign-in |
| `/module/<slug>` | GET | Requires sign-in; slugs: `mobile-esim`, `housing`, `first-night-kits`, `groceries`, `banking-finance`, `travel-transit`, `gym-memberships`, `events`, `community`, `services`, `notifications`, `help-support`, `settings` |

Unauthenticated visits to `/dashboard` or `/module/<slug>` redirect to `/login`.

## Notes and limitations

- **Demo login only.** Any valid email plus a non-empty password signs you in. The display name is derived from the email (`jane.doe@…` → "Jane Doe"). The password is read, checked for being non-empty and discarded; it is never stored or logged. Replace this with real authentication before any real use.
- **CSRF.** Flask-WTF is not used. Instead `app.py` has a small session-based CSRF token (`csrf_token()` / `csrf_is_valid()`) that every POST form includes and the login and logout routes check. It is intentionally minimal; if you add more forms, consider moving to Flask-WTF.
- **Sessions.** Flask's default signed-cookie session, `HttpOnly` and `SameSite=Lax`. Set `UNIGUIDE_SECRET_KEY` for anything beyond local use, and serve over HTTPS (and set `SESSION_COOKIE_SECURE`) if deployed.
- **Placeholders (genuine future integrations).** "Remember me", "Forgot password?", "Create account", Google/Apple sign-in, notifications, the capability "Open" buttons and "Contact support" only show prototype toast messages. The weather card, to-do list, recommendations and events are static sample content from the wireframe (see `data.py`). The to-do checkboxes are not saved between page loads.
- **Navigation** uses normal links to Flask routes; JavaScript is limited to small interactions (password toggle, form messages, mobile sidebar, search, checklist, toasts).
- Global search (press Enter) jumps to the first primary navigation item whose name contains the text.
- `data.py` keeps each module's `headline` and `summary` from the wireframe. The wireframe never displayed them; `summary` is now used as the page's meta description.
