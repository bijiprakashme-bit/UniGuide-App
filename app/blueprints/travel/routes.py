from flask import render_template, redirect, url_for, flash
from flask_login import login_required, current_user

from app.blueprints.travel import travel_bp
from app.blueprints.travel.forms import TravelEnquiryForm
from app.extensions import db
from app.models.travel import TransitInfo, TravelEnquiry


@travel_bp.route('/')
def index():
    transit_items = TransitInfo.query.filter(TransitInfo.is_active.is_(True)).all()
    form = TravelEnquiryForm()
    enquiries = []
    if current_user.is_authenticated:
        enquiries = (
            TravelEnquiry.query.filter_by(user_id=current_user.id)
            .order_by(TravelEnquiry.created_at.desc())
            .all()
        )
    return render_template(
        'travel/index.html',
        transit_items=transit_items,
        form=form,
        enquiries=enquiries,
        active='travel-transit',
        page_title='Travel & Transit',
    )


@travel_bp.route('/enquire', methods=['POST'])
@login_required
def enquire():
    form = TravelEnquiryForm()
    if form.validate_on_submit():
        entry = TravelEnquiry(
            user_id=current_user.id,
            enquiry_type=form.enquiry_type.data,
            airport=(form.airport.data or '').strip() or None,
            arrival_date=form.arrival_date.data,
            arrival_time=(form.arrival_time.data or '').strip() or None,
            destination=form.destination.data.strip(),
            passengers=form.passengers.data,
            notes=(form.notes.data or '').strip() or None,
            status='pending',
            is_demo=True,
        )
        db.session.add(entry)
        db.session.commit()
        flash('Demo request submitted — no actual booking made.', 'success')
        return redirect(url_for('travel.index'))

    transit_items = TransitInfo.query.filter(TransitInfo.is_active.is_(True)).all()
    enquiries = (
        TravelEnquiry.query.filter_by(user_id=current_user.id)
        .order_by(TravelEnquiry.created_at.desc())
        .all()
    )
    return render_template(
        'travel/index.html',
        transit_items=transit_items,
        form=form,
        enquiries=enquiries,
        active='travel-transit',
        page_title='Travel & Transit',
    )
