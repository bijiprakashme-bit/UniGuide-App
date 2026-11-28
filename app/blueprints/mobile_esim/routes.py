from flask import render_template
from flask_login import current_user

from app.blueprints.mobile_esim import mobile_esim_bp
from app.extensions import db
from app.models.checklist import ChecklistTask, UserChecklistItem

SAMPLE_ESIM_PLANS = [
    {
        'provider': 'Sample UK Mobile A',
        'plan': '15GB Student Starter eSIM',
        'price_gbp': '10.00',
        'validity': '30 days',
        'notes': 'Sample plan · UK calls + EU roaming · Instant QR activation',
    },
    {
        'provider': 'Sample UK Mobile B',
        'plan': '50GB Unlimited Calls eSIM',
        'price_gbp': '15.00',
        'validity': '30 days',
        'notes': 'Sample plan · No contract · Compatible with eSIM devices',
    },
]


@mobile_esim_bp.route('/')
def index():
    if current_user.is_authenticated:
        tasks = (
            db.session.query(ChecklistTask, UserChecklistItem)
            .outerjoin(
                UserChecklistItem,
                (UserChecklistItem.task_id == ChecklistTask.id)
                & (UserChecklistItem.user_id == current_user.id),
            )
            .filter(ChecklistTask.is_active.is_(True), ChecklistTask.module_slug == 'mobile-esim')
            .order_by(ChecklistTask.sort_order)
            .all()
        )
    else:
        tasks = [
            (t, None)
            for t in ChecklistTask.query.filter_by(is_active=True, module_slug='mobile-esim')
            .order_by(ChecklistTask.sort_order)
            .all()
        ]

    return render_template(
        'mobile_esim/index.html',
        plans=SAMPLE_ESIM_PLANS,
        tasks=tasks,
        is_demo=True,
        active='mobile-esim',
        page_title='Mobile & eSIM',
    )
