from datetime import datetime
from flask import render_template, redirect, url_for, flash, request, jsonify, abort
from flask_login import login_required, current_user
from sqlalchemy import or_

from app.blueprints.events import events_bp
from app.blueprints.events.forms import EventForm
from app.extensions import db
from app.models.event import Event, EventRsvp
from app.models.notification import Notification
from app.services.helpers import unique_slug, wants_json


@events_bp.route('/')
def index():
    category = (request.args.get('category') or '').strip()
    date_from = (request.args.get('date_from') or '').strip()
    date_to = (request.args.get('date_to') or '').strip()
    q = (request.args.get('q') or '').strip()
    page = request.args.get('page', 1, type=int)

    query = Event.query.filter(Event.is_active.is_(True))

    if category:
        query = query.filter(Event.category == category)
    if q:
        like = f'%{q}%'
        query = query.filter(or_(Event.title.ilike(like), Event.description.ilike(like)))
    if date_from:
        try:
            dt_from = datetime.strptime(date_from, '%Y-%m-%d')
            query = query.filter(Event.event_date >= dt_from)
        except ValueError:
            pass
    if date_to:
        try:
            dt_to = datetime.strptime(date_to, '%Y-%m-%d').replace(hour=23, minute=59, second=59)
            query = query.filter(Event.event_date <= dt_to)
        except ValueError:
            pass

    pagination = query.order_by(Event.event_date.asc()).paginate(
        page=page, per_page=9, error_out=False
    )

    user_rsvp_ids = set()
    if current_user.is_authenticated:
        user_rsvp_ids = {
            r.event_id
            for r in EventRsvp.query.filter_by(user_id=current_user.id, status='confirmed').all()
        }

    return render_template(
        'events/index.html',
        events=pagination.items,
        pagination=pagination,
        user_rsvp_ids=user_rsvp_ids,
        category=category,
        date_from=date_from,
        date_to=date_to,
        q=q,
        active='events',
        page_title='Events',
    )


@events_bp.route('/my-events')
@login_required
def my_events():
    rsvps = (
        EventRsvp.query.join(Event, EventRsvp.event_id == Event.id)
        .filter(
            EventRsvp.user_id == current_user.id,
            EventRsvp.status == 'confirmed',
            Event.is_active.is_(True),
        )
        .order_by(Event.event_date.asc())
        .all()
    )
    return render_template(
        'events/my_events.html',
        rsvps=rsvps,
        active='events',
        page_title='My Events',
    )


@events_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if current_user.role != 'admin':
        abort(403)

    form = EventForm()
    if form.validate_on_submit():
        event = Event(
            slug=unique_slug(Event, form.title.data),
            title=form.title.data.strip(),
            description=form.description.data.strip(),
            event_date=form.event_date.data,
            venue=form.venue.data.strip(),
            city=form.city.data.strip(),
            category=form.category.data,
            capacity=form.capacity.data,
            host_id=current_user.id,
            is_active=True,
            data_source='admin',
        )
        db.session.add(event)
        db.session.commit()
        flash('Event created successfully.', 'success')
        return redirect(url_for('events.detail', slug=event.slug))

    return render_template(
        'events/create.html',
        form=form,
        active='events',
        page_title='Create Event',
    )


@events_bp.route('/<slug>')
def detail(slug: str):
    event = Event.query.filter_by(slug=slug, is_active=True).first_or_404()
    user_rsvp = None
    if current_user.is_authenticated:
        user_rsvp = EventRsvp.query.filter_by(
            user_id=current_user.id, event_id=event.id, status='confirmed'
        ).first()

    return render_template(
        'events/detail.html',
        event=event,
        user_rsvp=user_rsvp,
        active='events',
        page_title=event.title,
    )


@events_bp.route('/<slug>/edit', methods=['GET', 'POST'])
@login_required
def edit(slug: str):
    event = Event.query.filter_by(slug=slug, is_active=True).first_or_404()
    if current_user.role != 'admin' and event.host_id != current_user.id:
        abort(403)

    form = EventForm(obj=event)
    if form.validate_on_submit():
        event.title = form.title.data.strip()
        event.description = form.description.data.strip()
        event.event_date = form.event_date.data
        event.venue = form.venue.data.strip()
        event.city = form.city.data.strip()
        event.category = form.category.data
        event.capacity = form.capacity.data
        db.session.commit()
        flash('Event updated successfully.', 'success')
        return redirect(url_for('events.detail', slug=event.slug))

    return render_template(
        'events/edit.html',
        event=event,
        form=form,
        active='events',
        page_title=f'Edit — {event.title}',
    )


@events_bp.route('/<slug>/rsvp', methods=['POST'])
@login_required
def rsvp(slug: str):
    event = Event.query.filter_by(slug=slug, is_active=True).first_or_404()
    existing = EventRsvp.query.filter_by(user_id=current_user.id, event_id=event.id).first()

    if existing and existing.status == 'confirmed':
        msg = 'You have already RSVPed to this event.'
        if wants_json():
            return jsonify({'ok': False, 'message': msg}), 400
        flash(msg, 'info')
        return redirect(url_for('events.detail', slug=slug))

    if event.spots_left <= 0:
        msg = 'Sorry, this event is at full capacity.'
        if wants_json():
            return jsonify({'ok': False, 'message': msg}), 400
        flash(msg, 'warning')
        return redirect(url_for('events.detail', slug=slug))

    if existing:
        existing.status = 'confirmed'
    else:
        db.session.add(EventRsvp(user_id=current_user.id, event_id=event.id, status='confirmed'))

    db.session.add(
        Notification(
            user_id=current_user.id,
            title=f'RSVP confirmed — {event.title}',
            body=f'{event.venue} · {event.event_date.strftime("%d %b %Y %H:%M")}',
            category='event',
            action_url=url_for('events.detail', slug=event.slug),
        )
    )
    db.session.commit()

    if wants_json():
        return jsonify({
            'ok': True,
            'message': 'RSVP confirmed!',
            'spots_left': event.spots_left,
            'reload': True,
        })
    flash('RSVP confirmed!', 'success')
    return redirect(url_for('events.detail', slug=slug))


@events_bp.route('/<slug>/cancel-rsvp', methods=['POST'])
@login_required
def cancel_rsvp(slug: str):
    event = Event.query.filter_by(slug=slug, is_active=True).first_or_404()
    existing = EventRsvp.query.filter_by(
        user_id=current_user.id, event_id=event.id, status='confirmed'
    ).first_or_404()

    existing.status = 'cancelled'
    db.session.commit()

    if wants_json():
        return jsonify({
            'ok': True,
            'message': 'RSVP cancelled.',
            'spots_left': event.spots_left,
            'reload': True,
        })
    flash('RSVP cancelled.', 'info')
    return redirect(url_for('events.detail', slug=slug))
