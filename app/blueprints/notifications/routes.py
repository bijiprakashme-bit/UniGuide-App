from flask import render_template, jsonify, abort
from flask_login import login_required, current_user

from app.blueprints.notifications import notifications_bp
from app.extensions import db
from app.models.notification import Notification


@notifications_bp.route('/')
@login_required
def index():
    items = (
        Notification.query.filter_by(user_id=current_user.id)
        .order_by(Notification.is_read.asc(), Notification.created_at.desc())
        .all()
    )
    return render_template(
        'notifications/index.html',
        notifications=items,
        active='notifications',
        page_title='Notifications',
    )


@notifications_bp.route('/<int:id>/read', methods=['POST'])
@login_required
def mark_read(id: int):
    notif = Notification.query.get_or_404(id)
    if notif.user_id != current_user.id:
        abort(403)
    notif.is_read = True
    db.session.commit()
    return jsonify({'ok': True, 'message': 'Notification marked as read.'})


@notifications_bp.route('/read-all', methods=['POST'])
@login_required
def mark_all_read():
    Notification.query.filter_by(user_id=current_user.id, is_read=False).update(
        {'is_read': True},
        synchronize_session='fetch',
    )
    db.session.commit()
    return jsonify({'ok': True, 'message': 'All notifications marked read.'})
