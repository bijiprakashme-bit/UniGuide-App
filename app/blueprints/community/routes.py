from flask import render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from sqlalchemy import or_

from app.blueprints.community import community_bp
from app.blueprints.community.forms import CommunityGroupForm
from app.extensions import db
from app.models.community import CommunityGroup, GroupMembership
from app.services.helpers import unique_slug, wants_json


@community_bp.route('/')
def index():
    q = (request.args.get('q') or '').strip()
    category = (request.args.get('category') or '').strip()
    university = (request.args.get('university') or '').strip()

    query = CommunityGroup.query.filter(CommunityGroup.is_active.is_(True))
    if q:
        like = f'%{q}%'
        query = query.filter(or_(CommunityGroup.name.ilike(like), CommunityGroup.description.ilike(like)))
    if category:
        query = query.filter(CommunityGroup.category == category)
    if university:
        query = query.filter(CommunityGroup.university.ilike(f'%{university}%'))

    groups = query.order_by(CommunityGroup.created_at.desc()).all()

    joined_ids = set()
    if current_user.is_authenticated:
        joined_ids = {
            m.group_id
            for m in GroupMembership.query.filter_by(user_id=current_user.id).all()
        }

    return render_template(
        'community/index.html',
        groups=groups,
        joined_ids=joined_ids,
        q=q,
        category=category,
        university=university,
        active='community',
        page_title='Community',
    )


@community_bp.route('/my-groups')
@login_required
def my_groups():
    memberships = (
        GroupMembership.query.join(CommunityGroup, GroupMembership.group_id == CommunityGroup.id)
        .filter(
            GroupMembership.user_id == current_user.id,
            CommunityGroup.is_active.is_(True),
        )
        .order_by(GroupMembership.joined_at.desc())
        .all()
    )
    return render_template(
        'community/my_groups.html',
        memberships=memberships,
        active='community',
        page_title='My Groups',
    )


@community_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    form = CommunityGroupForm()
    if form.validate_on_submit():
        group = CommunityGroup(
            slug=unique_slug(CommunityGroup, form.name.data),
            name=form.name.data.strip(),
            description=form.description.data.strip(),
            category=form.category.data,
            university=(form.university.data or '').strip() or None,
            owner_id=current_user.id,
            max_members=form.max_members.data,
            is_active=True,
        )
        db.session.add(group)
        db.session.flush()
        db.session.add(
            GroupMembership(group_id=group.id, user_id=current_user.id, role='moderator')
        )
        db.session.commit()
        flash('Community group created!', 'success')
        return redirect(url_for('community.detail', slug=group.slug))

    return render_template(
        'community/create.html',
        form=form,
        active='community',
        page_title='Create Community Group',
    )


@community_bp.route('/<slug>')
def detail(slug: str):
    group = CommunityGroup.query.filter_by(slug=slug, is_active=True).first_or_404()
    members = (
        GroupMembership.query.filter_by(group_id=group.id)
        .order_by(GroupMembership.joined_at.asc())
        .all()
    )
    membership = None
    if current_user.is_authenticated:
        membership = GroupMembership.query.filter_by(
            group_id=group.id, user_id=current_user.id
        ).first()

    return render_template(
        'community/detail.html',
        group=group,
        members=members,
        membership=membership,
        active='community',
        page_title=group.name,
    )


@community_bp.route('/<slug>/join', methods=['POST'])
@login_required
def join(slug: str):
    group = CommunityGroup.query.filter_by(slug=slug, is_active=True).first_or_404()
    existing = GroupMembership.query.filter_by(group_id=group.id, user_id=current_user.id).first()
    if existing:
        msg = 'You are already a member of this group.'
        if wants_json():
            return jsonify({'ok': False, 'message': msg}), 400
        flash(msg, 'info')
        return redirect(url_for('community.detail', slug=slug))

    if group.max_members is not None and len(group.memberships) >= group.max_members:
        msg = 'This group has reached its maximum member limit.'
        if wants_json():
            return jsonify({'ok': False, 'message': msg}), 400
        flash(msg, 'warning')
        return redirect(url_for('community.detail', slug=slug))

    db.session.add(GroupMembership(group_id=group.id, user_id=current_user.id, role='member'))
    db.session.commit()

    if wants_json():
        return jsonify({'ok': True, 'message': f'Joined {group.name}.'})
    flash(f'You joined {group.name}!', 'success')
    return redirect(url_for('community.detail', slug=slug))


@community_bp.route('/<slug>/leave', methods=['POST'])
@login_required
def leave(slug: str):
    group = CommunityGroup.query.filter_by(slug=slug, is_active=True).first_or_404()
    if group.owner_id == current_user.id:
        msg = 'Group owners cannot leave their own group.'
        if wants_json():
            return jsonify({'ok': False, 'message': msg}), 400
        flash(msg, 'warning')
        return redirect(url_for('community.detail', slug=slug))

    membership = GroupMembership.query.filter_by(
        group_id=group.id, user_id=current_user.id
    ).first_or_404()

    db.session.delete(membership)
    db.session.commit()

    if wants_json():
        return jsonify({'ok': True, 'message': f'Left {group.name}.'})
    flash(f'You left {group.name}.', 'info')
    return redirect(url_for('community.detail', slug=slug))
