from decimal import Decimal
from flask import render_template, redirect, url_for, flash, request, jsonify, abort
from flask_login import login_required, current_user
from sqlalchemy import or_

from app.blueprints.groceries import groceries_bp
from app.blueprints.groceries.forms import GroceryCheckoutForm
from app.extensions import db
from app.models.grocery import GroceryCategory, GroceryProduct, GroceryOrder, GroceryOrderItem
from app.models.notification import Notification
from app.services.helpers import wants_json


def _get_or_create_draft_order(user_id: int) -> GroceryOrder:
    order = GroceryOrder.query.filter_by(user_id=user_id, status='draft').first()
    if order is None:
        order = GroceryOrder(user_id=user_id, status='draft', total_gbp=Decimal('0.00'), is_demo=True)
        db.session.add(order)
        db.session.flush()
    return order


def _recompute_order_total(order: GroceryOrder) -> Decimal:
    total = sum(
        (Decimal(str(item.unit_price_gbp)) * item.quantity for item in order.items),
        Decimal('0.00'),
    )
    order.total_gbp = total
    return total


@groceries_bp.route('/')
def index():
    q = (request.args.get('q') or '').strip()
    dietary = (request.args.get('dietary') or '').strip()
    category_slug = (request.args.get('category') or '').strip()

    categories = GroceryCategory.query.order_by(GroceryCategory.sort_order).all()
    query = GroceryProduct.query.filter(GroceryProduct.is_available.is_(True))

    if category_slug:
        cat = GroceryCategory.query.filter_by(slug=category_slug).first()
        if cat:
            query = query.filter(GroceryProduct.category_id == cat.id)
    if q:
        like = f'%{q}%'
        query = query.filter(
            or_(
                GroceryProduct.name.ilike(like),
                GroceryProduct.description.ilike(like),
            )
        )
    if dietary:
        query = query.filter(GroceryProduct.dietary_tags.ilike(f'%{dietary}%'))

    products = query.order_by(GroceryProduct.name).all()
    return render_template(
        'groceries/index.html',
        categories=categories,
        products=products,
        q=q,
        dietary=dietary,
        selected_category=category_slug,
        active='groceries',
        page_title='Groceries',
    )


@groceries_bp.route('/category/<slug>')
def category(slug: str):
    cat = GroceryCategory.query.filter_by(slug=slug).first_or_404()
    categories = GroceryCategory.query.order_by(GroceryCategory.sort_order).all()
    products = (
        GroceryProduct.query.filter_by(category_id=cat.id, is_available=True)
        .order_by(GroceryProduct.name)
        .all()
    )
    return render_template(
        'groceries/index.html',
        categories=categories,
        current_category=cat,
        selected_category=cat.slug,
        products=products,
        q='',
        dietary='',
        active='groceries',
        page_title=f'{cat.name} — Groceries',
    )


@groceries_bp.route('/basket')
@login_required
def basket():
    order = GroceryOrder.query.filter_by(user_id=current_user.id, status='draft').first()
    if order:
        _recompute_order_total(order)
        db.session.commit()
    form = GroceryCheckoutForm()
    return render_template(
        'groceries/basket.html',
        order=order,
        basket=order,
        form=form,
        active='groceries',
        page_title='Grocery Basket',
    )


@groceries_bp.route('/basket/add', methods=['POST'])
@login_required
def basket_add():
    data = request.get_json(silent=True) or request.form
    product_id = data.get('product_id')
    try:
        product_id = int(product_id)
        qty = int(data.get('quantity', 1))
    except (TypeError, ValueError):
        if wants_json():
            return jsonify({'ok': False, 'message': 'Invalid product or quantity.'}), 400
        flash('Invalid product or quantity.', 'danger')
        return redirect(url_for('groceries.index'))

    if qty < 1:
        if wants_json():
            return jsonify({'ok': False, 'message': 'Quantity must be at least 1.'}), 400
        flash('Quantity must be at least 1.', 'danger')
        return redirect(url_for('groceries.index'))

    product = GroceryProduct.query.filter_by(id=product_id, is_available=True).first()
    if not product:
        if wants_json():
            return jsonify({'ok': False, 'message': 'Product not found or unavailable.'}), 404
        flash('Product not found or unavailable.', 'danger')
        return redirect(url_for('groceries.index'))

    order = _get_or_create_draft_order(current_user.id)
    item = GroceryOrderItem.query.filter_by(order_id=order.id, product_id=product.id).first()
    new_qty = (item.quantity if item else 0) + qty

    if product.stock_qty is not None and new_qty > product.stock_qty:
        msg = f'Only {product.stock_qty} in stock for {product.name}.'
        if wants_json():
            return jsonify({'ok': False, 'message': msg}), 400
        flash(msg, 'warning')
        return redirect(request.referrer or url_for('groceries.index'))

    if item:
        item.quantity = new_qty
        item.unit_price_gbp = Decimal(str(product.price))
    else:
        item = GroceryOrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=qty,
            unit_price_gbp=Decimal(str(product.price)),
        )
        db.session.add(item)

    db.session.flush()
    total = _recompute_order_total(order)
    db.session.commit()

    if wants_json():
        return jsonify({
            'ok': True,
            'message': f'Added {product.name} to basket.',
            'total_gbp': str(total),
            'item_count': sum(i.quantity for i in order.items),
        })

    flash(f'Added {product.name} to your basket.', 'success')
    return redirect(request.referrer or url_for('groceries.basket'))


@groceries_bp.route('/basket/update/<int:item_id>', methods=['POST'])
@login_required
def basket_update(item_id: int):
    item = GroceryOrderItem.query.get_or_404(item_id)
    if item.order.user_id != current_user.id or item.order.status != 'draft':
        abort(403)

    data = request.get_json(silent=True) or request.form
    try:
        qty = int(data.get('quantity', 1))
    except (TypeError, ValueError):
        if wants_json():
            return jsonify({'ok': False, 'message': 'Invalid quantity.'}), 400
        flash('Invalid quantity.', 'danger')
        return redirect(url_for('groceries.basket'))

    order = item.order
    if qty <= 0:
        db.session.delete(item)
        db.session.flush()
        total = _recompute_order_total(order)
        db.session.commit()
        if wants_json():
            return jsonify({'ok': True, 'message': 'Item removed.', 'total_gbp': str(total)})
        flash('Item removed from basket.', 'info')
        return redirect(url_for('groceries.basket'))

    if item.product.stock_qty is not None and qty > item.product.stock_qty:
        msg = f'Only {item.product.stock_qty} in stock for {item.product.name}.'
        if wants_json():
            return jsonify({'ok': False, 'message': msg}), 400
        flash(msg, 'warning')
        return redirect(url_for('groceries.basket'))

    item.quantity = qty
    total = _recompute_order_total(order)
    db.session.commit()

    if wants_json():
        return jsonify({'ok': True, 'message': 'Quantity updated.', 'total_gbp': str(total)})
    flash('Basket updated.', 'success')
    return redirect(url_for('groceries.basket'))


@groceries_bp.route('/basket/remove/<int:item_id>', methods=['POST'])
@login_required
def basket_remove(item_id: int):
    item = GroceryOrderItem.query.get_or_404(item_id)
    if item.order.user_id != current_user.id or item.order.status != 'draft':
        abort(403)

    order = item.order
    db.session.delete(item)
    db.session.flush()
    total = _recompute_order_total(order)
    db.session.commit()

    if wants_json():
        return jsonify({'ok': True, 'message': 'Item removed.', 'total_gbp': str(total)})
    flash('Item removed from basket.', 'info')
    return redirect(url_for('groceries.basket'))


@groceries_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    order = GroceryOrder.query.filter_by(user_id=current_user.id, status='draft').first()
    if not order or not order.items:
        flash('Your grocery basket is empty.', 'warning')
        return redirect(url_for('groceries.basket'))

    form = GroceryCheckoutForm()
    if not form.validate_on_submit():
        return render_template(
            'groceries/checkout.html',
            order=order,
            basket=order,
            form=form,
            active='groceries',
            page_title='Grocery Checkout',
        )

    # Recompute authoritative prices & total server-side
    for item in order.items:
        item.unit_price_gbp = Decimal(str(item.product.price))
    _recompute_order_total(order)

    order.delivery_address = form.delivery_address.data.strip()
    order.delivery_date = form.delivery_date.data
    order.notes = (form.notes.data or '').strip()
    order.status = 'submitted'
    order.is_demo = True

    db.session.add(
        Notification(
            user_id=current_user.id,
            title=f'Demo grocery order #{order.id} submitted',
            body=f'Total £{order.total_gbp:.2f} scheduled for {order.delivery_date.strftime("%d %b %Y")}.',
            category='order',
            action_url=url_for('groceries.order_detail', id=order.id),
        )
    )
    db.session.commit()

    flash('Demo grocery order placed — no real payment or delivery scheduled.', 'success')
    return redirect(url_for('groceries.order_detail', id=order.id))


@groceries_bp.route('/orders')
@login_required
def orders():
    user_orders = (
        GroceryOrder.query.filter(
            GroceryOrder.user_id == current_user.id,
            GroceryOrder.status != 'draft',
        )
        .order_by(GroceryOrder.created_at.desc())
        .all()
    )
    return render_template(
        'groceries/orders.html',
        orders=user_orders,
        active='groceries',
        page_title='Grocery Orders',
    )


@groceries_bp.route('/orders/<int:id>')
@login_required
def order_detail(id: int):
    order = GroceryOrder.query.get_or_404(id)
    if order.user_id != current_user.id and current_user.role != 'admin':
        abort(403)
    return render_template(
        'groceries/order_detail.html',
        order=order,
        active='groceries',
        page_title=f'Grocery Order #{order.id}',
    )
