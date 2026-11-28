from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user

from app.blueprints.settings import settings_bp
from app.blueprints.settings.forms import ProfileForm, PasswordChangeForm, NotificationPrefsForm
from app.extensions import db
from app.models.profile import Profile
from app.services.auth_service import log_audit


def _get_or_create_profile() -> Profile:
    if current_user.profile is None:
        profile = Profile(user_id=current_user.id, display_name=current_user.display_name)
        db.session.add(profile)
        db.session.commit()
    return current_user.profile


@settings_bp.route('/')
@login_required
def index():
    profile = _get_or_create_profile()
    profile_form = ProfileForm(obj=profile)
    password_form = PasswordChangeForm()
    notif_form = NotificationPrefsForm(obj=profile)
    return render_template(
        'settings/index.html',
        profile=profile,
        profile_form=profile_form,
        password_form=password_form,
        notif_form=notif_form,
        active='settings',
        page_title='Settings',
    )


@settings_bp.route('/profile', methods=['POST'])
@login_required
def update_profile():
    profile = _get_or_create_profile()
    profile_form = ProfileForm()
    if profile_form.validate_on_submit():
        profile.display_name = profile_form.display_name.data.strip()
        profile.university = (profile_form.university.data or '').strip() or None
        profile.course = (profile_form.course.data or '').strip() or None
        profile.city = (profile_form.city.data or '').strip() or 'Newcastle'
        profile.arrival_date = profile_form.arrival_date.data
        profile.bio = (profile_form.bio.data or '').strip() or None
        profile.dietary_preference = profile_form.dietary_preference.data
        db.session.commit()
        flash('Profile updated.', 'success')
        return redirect(url_for('settings.index'))

    return render_template(
        'settings/index.html',
        profile=profile,
        profile_form=profile_form,
        password_form=PasswordChangeForm(),
        notif_form=NotificationPrefsForm(obj=profile),
        active='settings',
        page_title='Settings',
    )


@settings_bp.route('/password', methods=['POST'])
@login_required
def change_password():
    profile = _get_or_create_profile()
    password_form = PasswordChangeForm()
    if password_form.validate_on_submit():
        if not current_user.check_password(password_form.current_password.data):
            flash('Current password is incorrect.', 'danger')
            return redirect(url_for('settings.index'))

        current_user.set_password(password_form.new_password.data)
        db.session.commit()
        log_audit(current_user.id, 'password_change', 'user', current_user.id, request.remote_addr)
        flash('Password changed successfully.', 'success')
        return redirect(url_for('settings.index'))

    return render_template(
        'settings/index.html',
        profile=profile,
        profile_form=ProfileForm(obj=profile),
        password_form=password_form,
        notif_form=NotificationPrefsForm(obj=profile),
        active='settings',
        page_title='Settings',
    )


@settings_bp.route('/notifications', methods=['POST'])
@login_required
def update_notifications():
    profile = _get_or_create_profile()
    notif_form = NotificationPrefsForm()
    if notif_form.validate_on_submit():
        profile.notify_events = bool(notif_form.notify_events.data)
        profile.notify_housing = bool(notif_form.notify_housing.data)
        profile.notify_orders = bool(notif_form.notify_orders.data)
        db.session.commit()
        flash('Notification preferences updated.', 'success')
    return redirect(url_for('settings.index'))
