from decimal import Decimal
from flask import render_template, redirect, url_for, flash, request, jsonify, abort
from flask_login import login_required, current_user

from app.blueprints.kits import kits_bp
from app.blueprints.kits.forms import KitCheckoutForm
from app.extensions import db
from app.models.kit import KitCategory, KitItem, KitOrder, KitOrderItem
from app.models.notification import Notification
from app.services.helpers import wants_json


def _get_or_create_draft_kit_order(user_id: int) -> KitOrder:
    order = KitOrder.query.filter_by(user_id=user_id, status='draft').first()
    if order is None:
        order = KitOrder(user_id=user_id, status='draft', total_gbp=Decimal('0.00'), is_demo=True)
        db.session.add(order)
        db.session.flush()
    return order


def _recompute_kit_total(order: KitOrder) -> Decimal:
    total = sum(
        (Decimal(str(item.unit_price_gbp)) * item.quantity for item in order.items),
        Decimal('0.00'),
    )
    order.total_gbp = total
    return total


@kits_bp.route('/')
def index():
    categories = KitCategory.query.order_by(KitCategory.sort_order).all()
    return render_template(
        'kits/index.html',
        categories=categories,
        active='first-night-kits',
        page_title='First-Night Kits',
    )


@kits_bp.route('/basket')
@login_required
def basket():
    order = KitOrder.query.filter_by(user_id=current_user.id, status='draft').first()
    if order:
        _recompute_kit_total(order)
        db.session.commit()
    form = KitCheckoutForm()
    return render_template(
        'kits/basket.html',
        order=order,
        basket=order,
        form=form,
        active='first-night-kits',
        page_title='Kit Basket',
    )


@kits_bp.route('/basket/add', methods=['POST'])
@login_required
def basket_add():
    data = request.get_json(silent=True) or request.form
    try:
        item_id = int(data.get('item_id'))
        qty = int(data.get('quantity', 1))
    except (TypeError, ValueError):
        if wants_json():
            return jsonify({'ok': False, 'message': 'Invalid kit item or quantity.'}), 400
        flash('Invalid kit item or quantity.', 'danger')
        return redirect(url_for('kits.index'))

    if qty < 1:
        if wants_json():
            return jsonify({'ok': False, 'message': 'Quantity must be at least 1.'}), 400
        flash('Quantity must be at least 1.', 'danger')
        return redirect(url_for('kits.index'))

    kit_item = KitItem.query.filter_by(id=item_id, is_available=True).first()
    if not kit_item:
        if wants_json():
            return jsonify({'ok': False, 'message': 'Kit item not found or unavailable.'}), 404
        flash('Kit item not found or unavailable.', 'danger')
        return redirect(url_for('kits.index'))

    order = _get_or_create_draft_kit_order(current_user.id)
    order_item = KitOrderItem.query.filter_by(order_id=order.id, item_id=kit_item.id).first()
    new_qty = (order_item.quantity if order_item else 0) + qty

    if kit_item.stock_qty is not None and new_qty > kit_item.stock_qty:
        msg = f'Only {kit_item.stock_qty} in stock for {kit_item.name}.'
        if wants_json():
            return jsonify({'ok': False, 'message': msg}), 400
        flash(msg, 'warning')
        return redirect(request.referrer or url_for('kits.index'))

    if order_item:
        order_item.quantity = new_qty
        order_item.unit_price_gbp = Decimal(str(kit_item.price_gbp))
    else:
        order_item = KitOrderItem(
            order_id=order.id,
            item_id=kit_item.id,
            quantity=qty,
            unit_price_gbp=Decimal(str(kit_item.price_gbp)),
        )
        db.session.add(order_item)

    db.session.flush()
    total = _recompute_kit_total(order)
    db.session.commit()

    if wants_json():
        return jsonify({
            'ok': True,
            'message': f'Added {kit_item.name} to kit basket.',
            'total_gbp': str(total),
            'item_count': sum(i.quantity for i in order.items),
        })

    flash(f'Added {kit_item.name} to your kit basket.', 'success')
    return redirect(request.referrer or url_for('kits.basket'))


@kits_bp.route('/basket/update/<int:item_id>', methods=['POST'])
@login_required
def basket_update(item_id: int):
    order_item = KitOrderItem.query.get_or_404(item_id)
    if order_item.order.user_id != current_user.id or order_item.order.status != 'draft':
        abort(403)

    data = request.get_json(silent=True) or request.form
    try:
        qty = int(data.get('quantity', 1))
    except (TypeError, ValueError):
        if wants_json():
            return jsonify({'ok': False, 'message': 'Invalid quantity.'}), 400
        flash('Invalid quantity.', 'danger')
        return redirect(url_for('kits.basket'))

    order = order_item.order
    if qty <= 0:
        db.session.delete(order_item)
        db.session.flush()
        total = _recompute_kit_total(order)
        db.session.commit()
        if wants_json():
            return jsonify({'ok': True, 'message': 'Item removed.', 'total_gbp': str(total)})
        flash('Item removed from kit basket.', 'info')
        return redirect(url_for('kits.basket'))

    if order_item.item.stock_qty is not None and qty > order_item.item.stock_qty:
        msg = f'Only {order_item.item.stock_qty} in stock for {order_item.item.name}.'
        if wants_json():
            return jsonify({'ok': False, 'message': msg}), 400
        flash(msg, 'warning')
        return redirect(url_for('kits.basket'))

    order_item.quantity = qty
    total = _recompute_kit_total(order)
    db.session.commit()

    if wants_json():
        return jsonify({'ok': True, 'message': 'Quantity updated.', 'total_gbp': str(total)})
    flash('Kit basket updated.', 'success')
    return redirect(url_for('kits.basket'))


@kits_bp.route('/basket/remove/<int:item_id>', methods=['POST'])
@login_required
def basket_remove(item_id: int):
    order_item = KitOrderItem.query.get_or_404(item_id)
    if order_item.order.user_id != current_user.id or order_item.order.status != 'draft':
        abort(403)

    order = order_item.order
    db.session.delete(order_item)
    db.session.flush()
    total = _recompute_kit_total(order)
    db.session.commit()

    if wants_json():
        return jsonify({'ok': True, 'message': 'Item removed.', 'total_gbp': str(total)})
    flash('Item removed from kit basket.', 'info')
    return redirect(url_for('kits.basket'))


@kits_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    order = KitOrder.query.filter_by(user_id=current_user.id, status='draft').first()
    if not order or not order.items:
        flash('Your kit basket is empty.', 'warning')
        return redirect(url_for('kits.basket'))

    form = KitCheckoutForm()
    if not form.validate_on_submit():
        return render_template(
            'kits/checkout.html',
            order=order,
            basket=order,
            form=form,
            active='first-night-kits',
            page_title='Kit Checkout',
        )

    for oi in order.items:
        oi.unit_price_gbp = Decimal(str(oi.item.price_gbp))
    _recompute_kit_total(order)

    order.delivery_address = form.delivery_address.data.strip()
    order.delivery_date = form.delivery_date.data
    order.delivery_window = form.delivery_window.data
    order.status = 'submitted'
    order.is_demo = True

    db.session.add(
        Notification(
            user_id=current_user.id,
            title=f'Demo kit order #{order.id} submitted',
            body=f'Total £{order.total_gbp:.2f} scheduled for {order.delivery_date.strftime("%d %b %Y")} ({order.delivery_window}).',
            category='order',
            action_url=url_for('kits.order_detail', id=order.id),
        )
    )
    db.session.commit()

    flash('Demo kit order placed — no real payment or delivery scheduled.', 'success')
    return redirect(url_for('kits.order_detail', id=order.id))


@kits_bp.route('/orders')
@login_required
def orders():
    user_orders = (
        KitOrder.query.filter(
            KitOrder.user_id == current_user.id,
            KitOrder.status != 'draft',
        )
        .order_by(KitOrder.created_at.desc())
        .all()
    )
    return render_template(
        'kits/orders.html',
        orders=user_orders,
        active='first-night-kits',
        page_title='Kit Orders',
    )


@kits_bp.route('/orders/<int:id>')
@login_required
def order_detail(id: int):
    order = KitOrder.query.get_or_404(id)
    if order.user_id != current_user.id and current_user.role != 'admin':
        abort(403)
    return render_template(
        'kits/order_detail.html',
        order=order,
        active='first-night-kits',
        page_title=f'Kit Order #{order.id}',
    )


@kits_bp.route('/<slug>')
def category(slug: str):
    cat = KitCategory.query.filter_by(slug=slug).first_or_404()
    items = (
        KitItem.query.filter_by(category_id=cat.id, is_available=True)
        .order_by(KitItem.name)
        .all()
    )
    return render_template(
        'kits/category.html',
        category=cat,
        items=items,
        active='first-night-kits',
        page_title=f'{cat.name} — First-Night Kits',
    )
