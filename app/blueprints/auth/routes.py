import json
import secrets
import urllib.error
import urllib.parse
import urllib.request

from flask import current_app, render_template, redirect, url_for, flash, request, session
from flask_login import login_user, logout_user, login_required, current_user

from app.blueprints.auth import auth_bp
from app.blueprints.auth.forms import LoginForm, RegistrationForm
from app.services.auth_service import get_user_by_email, register_user, log_audit
from app.services.helpers import is_safe_url

GOOGLE_AUTH_URL = 'https://accounts.google.com/o/oauth2/v2/auth'
GOOGLE_TOKEN_URL = 'https://oauth2.googleapis.com/token'
GOOGLE_USERINFO_URL = 'https://openidconnect.googleapis.com/v1/userinfo'


def _google_oauth_config() -> tuple[str, str, str]:
    client_id = (current_app.config.get('GOOGLE_CLIENT_ID') or '').strip()
    client_secret = (current_app.config.get('GOOGLE_CLIENT_SECRET') or '').strip()
    redirect_uri = (
        current_app.config.get('GOOGLE_REDIRECT_URI')
        or url_for('auth.google_callback', _external=True)
    )
    return client_id, client_secret, redirect_uri


def _google_oauth_enabled() -> bool:
    client_id, client_secret, _ = _google_oauth_config()
    return bool(client_id and client_secret)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))

    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data.lower().strip()
        user = get_user_by_email(email)
        if user and user.is_active and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            log_audit(user.id, 'login', 'user', user.id, request.remote_addr)
            flash('Signed in successfully. Welcome to your dashboard!', 'success')
            next_page = request.args.get('next')
            if next_page and is_safe_url(next_page):
                return redirect(next_page)
            return redirect(url_for('dashboard.index'))

        log_audit(None, 'login_failed', 'user', None, request.remote_addr)
        flash('Invalid email or password.', 'danger')

    return render_template(
        'login.html',
        form=form,
        page_title='Sign in',
        google_oauth_enabled=_google_oauth_enabled(),
    )


@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    log_audit(current_user.id, 'logout', 'user', current_user.id, request.remote_addr)
    logout_user()
    flash('You have been signed out.', 'info')
    return redirect(url_for('auth.login'))


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))

    form = RegistrationForm()
    if form.validate_on_submit():
        user = register_user(
            email=form.email.data,
            password=form.password.data,
            display_name=form.display_name.data,
            university=form.university.data,
        )
        login_user(user)
        log_audit(user.id, 'register', 'user', user.id, request.remote_addr)
        flash('Account created! Welcome to UniGuide.', 'success')
        return redirect(url_for('dashboard.index'))

    return render_template('auth/register.html', form=form, page_title='Create Account')


@auth_bp.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        flash('Demo only: no email provider configured.', 'warning')
    return render_template('auth/forgot_password.html', page_title='Password Recovery')


@auth_bp.route('/google')
def google_login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))

    client_id, client_secret, redirect_uri = _google_oauth_config()
    if not client_id or not client_secret:
        flash(
            'Google OAuth is not configured yet. Add GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET to your .env file.',
            'warning',
        )
        return redirect(url_for('auth.login'))

    state = secrets.token_urlsafe(32)
    session['google_oauth_state'] = state
    params = urllib.parse.urlencode({
        'client_id': client_id,
        'redirect_uri': redirect_uri,
        'response_type': 'code',
        'scope': 'openid email profile',
        'state': state,
        'prompt': 'select_account',
    })
    return redirect(f'{GOOGLE_AUTH_URL}?{params}')


@auth_bp.route('/google/callback')
def google_callback():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))

    if request.args.get('error'):
        flash('Google sign-in was cancelled or denied.', 'warning')
        return redirect(url_for('auth.login'))

    expected_state = session.pop('google_oauth_state', None)
    returned_state = request.args.get('state')
    if not expected_state or not returned_state or not secrets.compare_digest(expected_state, returned_state):
        flash('Invalid Google sign-in state. Please try again.', 'danger')
        return redirect(url_for('auth.login'))

    code = request.args.get('code')
    if not code:
        flash('Missing authorization code from Google.', 'danger')
        return redirect(url_for('auth.login'))

    client_id, client_secret, redirect_uri = _google_oauth_config()
    if not client_id or not client_secret:
        flash('Google OAuth is not configured on this server.', 'danger')
        return redirect(url_for('auth.login'))

    try:
        token_data = urllib.parse.urlencode({
            'code': code,
            'client_id': client_id,
            'client_secret': client_secret,
            'redirect_uri': redirect_uri,
            'grant_type': 'authorization_code',
        }).encode('utf-8')
        token_req = urllib.request.Request(
            GOOGLE_TOKEN_URL,
            data=token_data,
            headers={'Content-Type': 'application/x-www-form-urlencoded'},
        )
        with urllib.request.urlopen(token_req, timeout=8) as resp:
            tokens = json.loads(resp.read().decode('utf-8'))

        access_token = tokens.get('access_token')
        if not access_token:
            flash('Could not obtain access token from Google.', 'danger')
            return redirect(url_for('auth.login'))

        userinfo_req = urllib.request.Request(
            GOOGLE_USERINFO_URL,
            headers={'Authorization': f'Bearer {access_token}'},
        )
        with urllib.request.urlopen(userinfo_req, timeout=8) as resp:
            userinfo = json.loads(resp.read().decode('utf-8'))
    except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError, ValueError):
        flash('Unable to verify your Google account right now. Please try again.', 'danger')
        return redirect(url_for('auth.login'))

    email = (userinfo.get('email') or '').lower().strip()
    if not email or not userinfo.get('email_verified', False):
        flash('A verified Google email address is required to sign in.', 'danger')
        return redirect(url_for('auth.login'))

    user = get_user_by_email(email)
    if user is None:
        display_name = (userinfo.get('name') or email.split('@')[0]).strip()[:100]
        user = register_user(
            email=email,
            password=secrets.token_urlsafe(32),
            display_name=display_name,
        )
        log_audit(user.id, 'google_register', 'user', user.id, request.remote_addr)

    if not user.is_active:
        flash('This account is inactive. Please contact support.', 'danger')
        return redirect(url_for('auth.login'))

    login_user(user)
    log_audit(user.id, 'google_login', 'user', user.id, request.remote_addr)
    flash('Signed in with Google. Welcome to your dashboard!', 'success')
    return redirect(url_for('dashboard.index'))
