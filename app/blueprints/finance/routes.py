from collections import defaultdict
from flask import render_template, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user

from app.blueprints.finance import finance_bp
from app.extensions import db
from app.models.finance import FinanceGuide, UserFinanceProgress
from app.services.helpers import wants_json


@finance_bp.route('/')
def index():
    guides = (
        FinanceGuide.query.filter(FinanceGuide.is_active.is_(True))
        .order_by(FinanceGuide.sort_order.asc())
        .all()
    )
    grouped = defaultdict(list)
    for g in guides:
        grouped[g.category or 'general'].append(g)

    completed_ids = set()
    if current_user.is_authenticated:
        completed_ids = {
            p.guide_id
            for p in UserFinanceProgress.query.filter_by(
                user_id=current_user.id, is_complete=True
            ).all()
        }

    return render_template(
        'finance/index.html',
        grouped_guides=dict(grouped),
        completed_ids=completed_ids,
        active='banking-finance',
        page_title='Banking & Finance',
    )


@finance_bp.route('/guide/<int:id>/toggle', methods=['POST'])
@login_required
def toggle_guide(id: int):
    FinanceGuide.query.get_or_404(id)
    progress = UserFinanceProgress.query.filter_by(
        user_id=current_user.id, guide_id=id
    ).first()
    if progress is None:
        progress = UserFinanceProgress(
            user_id=current_user.id, guide_id=id, is_complete=True
        )
        db.session.add(progress)
    else:
        progress.is_complete = not progress.is_complete

    db.session.commit()

    if wants_json():
        return jsonify({
            'ok': True,
            'message': 'Progress updated.',
            'is_complete': progress.is_complete,
        })
    flash('Finance checklist updated.', 'success')
    return redirect(url_for('finance.index'))
