from sqlalchemy import (
    Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Enum, UniqueConstraint
)
from sqlalchemy.orm import relationship
from app.extensions import db


class CommunityGroup(db.Model):
    __tablename__ = 'community_groups'

    id = Column(Integer, primary_key=True)
    slug = Column(String(200), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    category = Column(String(50))  # study, sports, cultural, social
    university = Column(String(200))
    owner_id = Column(Integer, ForeignKey('users.id', ondelete='SET NULL'), nullable=True)
    is_active = Column(Boolean, default=True)
    max_members = Column(Integer, nullable=True)
    created_at = Column(DateTime, server_default=db.func.now())

    owner = relationship('User', foreign_keys=[owner_id])
    memberships = relationship('GroupMembership', back_populates='group', cascade='all,delete-orphan')

    def __repr__(self) -> str:
        return f'<CommunityGroup {self.name}>'


class GroupMembership(db.Model):
    __tablename__ = 'group_memberships'
    __table_args__ = (UniqueConstraint('group_id', 'user_id'),)

    id = Column(Integer, primary_key=True)
    group_id = Column(Integer, ForeignKey('community_groups.id', ondelete='CASCADE'), nullable=False)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    role = Column(Enum('member', 'moderator'), default='member', nullable=False)
    joined_at = Column(DateTime, server_default=db.func.now())

    group = relationship('CommunityGroup', back_populates='memberships')
    user = relationship('User')

    def __repr__(self) -> str:
        return f'<GroupMembership user={self.user_id} group={self.group_id} role={self.role}>'
