from datetime import datetime
from flask import render_template, jsonify, request
from flask_login import login_required, current_user

from app.blueprints.dashboard import dashboard_bp
from app.extensions import db
from app.models.checklist import ChecklistTask, UserChecklistItem
from app.models.event import Event
from app.models.housing import HousingListing
from app.services.auth_service import get_unread_notification_count
from app.services.weather_service import get_weather_for_city, get_weather_for_coords

DASHBOARD_SERVICES = [
    {'slug': 'mobile-esim', 'endpoint': 'mobile_esim.index', 'name': 'Mobile & eSIM', 'icon': 'smartphone', 'tagline': 'Get your UK number'},
    {'slug': 'housing', 'endpoint': 'housing.index', 'name': 'Housing', 'icon': 'home_work', 'tagline': 'Find verified accommodation'},
    {'slug': 'kits', 'endpoint': 'kits.index', 'name': 'First-Night Kits', 'icon': 'inventory_2', 'tagline': 'Prepare your essentials'},
    {'slug': 'groceries', 'endpoint': 'groceries.index', 'name': 'Groceries', 'icon': 'shopping_cart', 'tagline': 'Plan weekly deliveries'},
    {'slug': 'finance', 'endpoint': 'finance.index', 'name': 'Banking & Finance', 'icon': 'account_balance', 'tagline': 'Open your UK account'},
    {'slug': 'travel', 'endpoint': 'travel.index', 'name': 'Travel & Transit', 'icon': 'directions_transit', 'tagline': 'Plan airport & city travel'},
    {'slug': 'gyms', 'endpoint': 'gyms.index', 'name': 'Gym & Memberships', 'icon': 'fitness_center', 'tagline': 'Explore local gyms'},
    {'slug': 'events', 'endpoint': 'events.index', 'name': 'Events', 'icon': 'event', 'tagline': 'Join campus activities'},
    {'slug': 'community', 'endpoint': 'community.index', 'name': 'Community', 'icon': 'forum', 'tagline': 'Connect with students'},
]


@dashboard_bp.route('/')
@login_required
def index():
    tasks = (
        db.session.query(ChecklistTask, UserChecklistItem)
        .outerjoin(
            UserChecklistItem,
            (UserChecklistItem.task_id == ChecklistTask.id)
            & (UserChecklistItem.user_id == current_user.id),
        )
        .filter(ChecklistTask.is_active.is_(True))
        .order_by(ChecklistTask.sort_order)
        .all()
    )

    events = (
        Event.query.filter(
            Event.is_active.is_(True),
            Event.event_date >= datetime.utcnow(),
        )
        .order_by(Event.event_date)
        .limit(3)
        .all()
    )

    recommendations = (
        HousingListing.query.filter_by(is_active=True, is_verified=True)
        .order_by(HousingListing.created_at.desc())
        .limit(2)
        .all()
    )

    unread_count = get_unread_notification_count(current_user.id)
    user_city = current_user.profile.city if current_user.profile and current_user.profile.city else 'Newcastle'
    weather = get_weather_for_city(user_city)

    return render_template(
        'dashboard.html',
        tasks=tasks,
        events=events,
        recommendations=recommendations,
        weather=weather,
        services=DASHBOARD_SERVICES,
        profile=current_user.profile,
        student_name=current_user.display_name,
        unread_count=unread_count,
        active='dashboard',
        page_title='Dashboard',
    )


@dashboard_bp.route('/checklist/<int:task_id>/toggle', methods=['POST'])
@login_required
def toggle_checklist(task_id: int):
    ChecklistTask.query.get_or_404(task_id)
    item = UserChecklistItem.query.filter_by(user_id=current_user.id, task_id=task_id).first()
    if item is None:
        item = UserChecklistItem(
            user_id=current_user.id,
            task_id=task_id,
            is_complete=True,
            completed_at=datetime.utcnow(),
        )
        db.session.add(item)
    else:
        item.is_complete = not item.is_complete
        item.completed_at = datetime.utcnow() if item.is_complete else None

    db.session.commit()
    return jsonify({'ok': True, 'message': 'Checklist updated.', 'is_complete': item.is_complete})


@dashboard_bp.route('/checklist/reset', methods=['POST'])
@login_required
def reset_checklist():
    UserChecklistItem.query.filter_by(user_id=current_user.id).update(
        {'is_complete': False, 'completed_at': None},
        synchronize_session='fetch',
    )
    db.session.commit()
    return jsonify({'ok': True, 'message': 'Checklist reset.'})


@dashboard_bp.route('/weather', methods=['GET'])
@login_required
def weather_by_coords():
    raw_lat = request.args.get('lat', '')
    raw_lon = request.args.get('lon', '')
    try:
        lat = float(raw_lat)
        lon = float(raw_lon)
        weather = get_weather_for_coords(lat, lon)
    except (TypeError, ValueError):
        return jsonify({'ok': False, 'message': 'Invalid latitude or longitude.'}), 400
    return jsonify({'ok': True, 'weather': weather})
