import json
from decimal import Decimal, InvalidOperation
from flask import render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from sqlalchemy import or_

from app.blueprints.housing import housing_bp
from app.blueprints.housing.forms import ViewingRequestForm
from app.extensions import db
from app.models.housing import HousingListing, HousingFavourite, ViewingRequest
from app.models.notification import Notification


def _parse_json_list(raw):
    if not raw:
        return []
    try:
        data = json.loads(raw)
        return data if isinstance(data, list) else []
    except (ValueError, TypeError):
        return []


@housing_bp.route('/')
def index():
    q = (request.args.get('q') or '').strip()
    room_type = (request.args.get('room_type') or '').strip()
    area = (request.args.get('area') or '').strip()
    min_rent_raw = (request.args.get('min_rent') or '').strip()
    max_rent_raw = (request.args.get('max_rent') or '').strip()
    page = request.args.get('page', 1, type=int)

    query = HousingListing.query.filter(HousingListing.is_active.is_(True))

    if q:
        like = f'%{q}%'
        query = query.filter(
            or_(
                HousingListing.title.ilike(like),
                HousingListing.description.ilike(like),
                HousingListing.area.ilike(like),
                HousingListing.city.ilike(like),
            )
        )
    if room_type:
        query = query.filter(HousingListing.room_type == room_type)
    if area:
        query = query.filter(HousingListing.area.ilike(f'%{area}%'))
    if min_rent_raw:
        try:
            query = query.filter(HousingListing.rent_pcm >= Decimal(min_rent_raw))
        except InvalidOperation:
            pass
    if max_rent_raw:
        try:
            query = query.filter(HousingListing.rent_pcm <= Decimal(max_rent_raw))
        except InvalidOperation:
            pass

    pagination = query.order_by(HousingListing.created_at.desc()).paginate(
        page=page, per_page=9, error_out=False
    )

    favourite_ids = set()
    if current_user.is_authenticated:
        favourite_ids = {
            f.listing_id
            for f in HousingFavourite.query.filter_by(user_id=current_user.id).all()
        }

    return render_template(
        'housing/index.html',
        listings=pagination.items,
        pagination=pagination,
        favourite_ids=favourite_ids,
        q=q,
        room_type=room_type,
        area=area,
        min_rent=min_rent_raw,
        max_rent=max_rent_raw,
        active='housing',
        page_title='Housing',
    )


@housing_bp.route('/favourites')
@login_required
def favourites():
    favs = (
        HousingListing.query.join(
            HousingFavourite, HousingFavourite.listing_id == HousingListing.id
        )
        .filter(
            HousingFavourite.user_id == current_user.id,
            HousingListing.is_active.is_(True),
        )
        .order_by(HousingFavourite.created_at.desc())
        .all()
    )
    return render_template(
        'housing/favourites.html',
        listings=favs,
        favourite_ids={l.id for l in favs},
        active='housing',
        page_title='Saved Housing',
    )


@housing_bp.route('/<slug>')
def detail(slug: str):
    listing = HousingListing.query.filter_by(slug=slug, is_active=True).first_or_404()
    is_favourite = False
    existing_request = None
    if current_user.is_authenticated:
        is_favourite = (
            HousingFavourite.query.filter_by(
                user_id=current_user.id, listing_id=listing.id
            ).first()
            is not None
        )
        existing_request = (
            ViewingRequest.query.filter_by(
                user_id=current_user.id, listing_id=listing.id
            )
            .order_by(ViewingRequest.created_at.desc())
            .first()
        )

    amenities = _parse_json_list(listing.amenities)
    images = _parse_json_list(listing.images)
    form = ViewingRequestForm()

    return render_template(
        'housing/detail.html',
        listing=listing,
        amenities=amenities,
        images=images,
        is_favourite=is_favourite,
        existing_request=existing_request,
        form=form,
        active='housing',
        page_title=listing.title,
    )


@housing_bp.route('/<int:id>/favourite', methods=['POST'])
@login_required
def toggle_favourite(id: int):
    HousingListing.query.get_or_404(id)
    fav = HousingFavourite.query.filter_by(user_id=current_user.id, listing_id=id).first()
    if fav:
        db.session.delete(fav)
        db.session.commit()
        return jsonify({'ok': True, 'message': 'Removed from favourites.', 'saved': False})

    db.session.add(HousingFavourite(user_id=current_user.id, listing_id=id))
    db.session.commit()
    return jsonify({'ok': True, 'message': 'Saved to favourites.', 'saved': True})


@housing_bp.route('/<slug>/enquire', methods=['GET', 'POST'])
@login_required
def enquire(slug: str):
    listing = HousingListing.query.filter_by(slug=slug, is_active=True).first_or_404()
    form = ViewingRequestForm()

    if form.validate_on_submit():
        vr = ViewingRequest(
            user_id=current_user.id,
            listing_id=listing.id,
            preferred_date=form.preferred_date.data,
            message=(form.message.data or '').strip(),
            status='pending',
        )
        db.session.add(vr)
        db.session.add(
            Notification(
                user_id=current_user.id,
                title=f'Viewing request sent — {listing.title}',
                body=f'Demo viewing request for {form.preferred_date.data.strftime("%d %b %Y")}.',
                category='housing',
                action_url=url_for('housing.detail', slug=listing.slug),
            )
        )
        db.session.commit()
        flash('Viewing request submitted (demo — no external booking made).', 'success')
        return redirect(url_for('housing.detail', slug=listing.slug))

    return render_template(
        'housing/enquire.html',
        listing=listing,
        form=form,
        active='housing',
        page_title=f'Enquire — {listing.title}',
    )
