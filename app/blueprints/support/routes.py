from flask import render_template, redirect, url_for, flash, abort
from flask_login import login_required, current_user

from app.blueprints.support import support_bp
from app.blueprints.support.forms import SupportTicketForm, TicketReplyForm
from app.extensions import db
from app.models.support import SupportTicket, TicketReply

FAQS = [
    {
        'category': 'General',
        'q': 'Is UniGuide connected to live payment or booking providers?',
        'a': 'No. This is a local demo application. Orders, viewing requests, and enquiries are stored in your local database with no external charges or bookings.',
    },
    {
        'category': 'Housing',
        'q': 'How do housing viewing requests work?',
        'a': 'Submitting a viewing request records your preferred date and message in the demo database and creates a confirmation notification.',
    },
    {
        'category': 'Groceries & Kits',
        'q': 'How are basket totals calculated?',
        'a': 'All basket and order totals are calculated server-side from database prices using exact Decimal arithmetic.',
    },
]


@support_bp.route('/')
def index():
    form = SupportTicketForm()
    return render_template(
        'support/index.html',
        faqs=FAQS,
        form=form,
        active='help-support',
        page_title='Help & Support',
    )


@support_bp.route('/ticket', methods=['POST'])
@login_required
def create_ticket():
    form = SupportTicketForm()
    if form.validate_on_submit():
        ticket = SupportTicket(
            user_id=current_user.id,
            subject=form.subject.data.strip(),
            category=form.category.data,
            body=form.body.data.strip(),
            status='open',
        )
        db.session.add(ticket)
        db.session.commit()
        flash('Support ticket submitted.', 'success')
        return redirect(url_for('support.ticket_detail', id=ticket.id))

    return render_template(
        'support/index.html',
        faqs=FAQS,
        form=form,
        active='help-support',
        page_title='Help & Support',
    )


@support_bp.route('/tickets')
@login_required
def tickets():
    if current_user.role == 'admin':
        items = SupportTicket.query.order_by(SupportTicket.created_at.desc()).all()
    else:
        items = (
            SupportTicket.query.filter_by(user_id=current_user.id)
            .order_by(SupportTicket.created_at.desc())
            .all()
        )
    return render_template(
        'support/tickets.html',
        tickets=items,
        active='help-support',
        page_title='My Support Tickets',
    )


@support_bp.route('/tickets/<int:id>', methods=['GET', 'POST'])
@login_required
def ticket_detail(id: int):
    ticket = SupportTicket.query.get_or_404(id)
    if ticket.user_id != current_user.id and current_user.role != 'admin':
        abort(403)

    form = TicketReplyForm()
    if form.validate_on_submit():
        reply = TicketReply(
            ticket_id=ticket.id,
            author_id=current_user.id,
            body=form.body.data.strip(),
            is_staff=(current_user.role == 'admin'),
        )
        db.session.add(reply)
        if current_user.role == 'admin' and ticket.status == 'open':
            ticket.status = 'in_review'
        db.session.commit()
        flash('Reply posted.', 'success')
        return redirect(url_for('support.ticket_detail', id=ticket.id))

    return render_template(
        'support/ticket_detail.html',
        ticket=ticket,
        form=form,
        active='help-support',
        page_title=f'Ticket #{ticket.id}',
    )
