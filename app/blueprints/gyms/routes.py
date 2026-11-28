import json
from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from sqlalchemy import or_

from app.blueprints.gyms import gyms_bp
from app.blueprints.gyms.forms import GymEnquiryForm
from app.extensions import db
from app.models.gym import GymListing, GymEnquiry


def _parse_json(raw):
    if not raw:
        return []
    try:
        data = json.loads(raw)
        return data if isinstance(data, list) else []
    except (ValueError, TypeError):
        return []


@gyms_bp.route('/')
def index():
    q = (request.args.get('q') or '').strip()
    city = (request.args.get('city') or '').strip()

    query = GymListing.query.filter(GymListing.is_active.is_(True))
    if q:
        like = f'%{q}%'
        query = query.filter(or_(GymListing.name.ilike(like), GymListing.description.ilike(like)))
    if city:
        query = query.filter(GymListing.city.ilike(f'%{city}%'))

    gyms = query.order_by(GymListing.name.asc()).all()
    return render_template(
        'gyms/index.html',
        gyms=gyms,
        q=q,
        city=city,
        active='gym-memberships',
        page_title='Gym & Memberships',
    )


@gyms_bp.route('/<slug>')
def detail(slug: str):
    gym = GymListing.query.filter_by(slug=slug, is_active=True).first_or_404()
    facilities = _parse_json(gym.facilities)
    membership_options = _parse_json(gym.membership_options)
    form = GymEnquiryForm()
    return render_template(
        'gyms/detail.html',
        gym=gym,
        facilities=facilities,
        membership_options=membership_options,
        form=form,
        active='gym-memberships',
        page_title=gym.name,
    )


@gyms_bp.route('/<slug>/enquire', methods=['POST'])
@login_required
def enquire(slug: str):
    gym = GymListing.query.filter_by(slug=slug, is_active=True).first_or_404()
    form = GymEnquiryForm()
    if form.validate_on_submit():
        enquiry = GymEnquiry(
            user_id=current_user.id,
            gym_id=gym.id,
            membership_option=form.membership_option.data.strip(),
            message=(form.message.data or '').strip() or None,
            status='pending',
        )
        db.session.add(enquiry)
        db.session.commit()
        flash('Enquiry submitted — no membership activated.', 'success')
        return redirect(url_for('gyms.detail', slug=gym.slug))

    facilities = _parse_json(gym.facilities)
    membership_options = _parse_json(gym.membership_options)
    return render_template(
        'gyms/detail.html',
        gym=gym,
        facilities=facilities,
        membership_options=membership_options,
        form=form,
        active='gym-memberships',
        page_title=gym.name,
    )
