from sqlalchemy import (
    Column, Integer, String, Boolean, DateTime, ForeignKey, UniqueConstraint
)
from sqlalchemy.orm import relationship
from app.extensions import db


class ChecklistTask(db.Model):
    __tablename__ = 'checklist_tasks'

    id = Column(Integer, primary_key=True)
    slug = Column(String(200), unique=True, nullable=False, index=True)
    title = Column(String(200), nullable=False)
    subtitle = Column(String(300))
    sort_order = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    module_slug = Column(String(50))

    user_items = relationship('UserChecklistItem', back_populates='task', cascade='all,delete-orphan')

    def __repr__(self) -> str:
        return f'<ChecklistTask {self.title}>'


class UserChecklistItem(db.Model):
    __tablename__ = 'user_checklist_items'
    __table_args__ = (UniqueConstraint('user_id', 'task_id'),)

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    task_id = Column(Integer, ForeignKey('checklist_tasks.id', ondelete='CASCADE'), nullable=False)
    is_complete = Column(Boolean, default=False)
    completed_at = Column(DateTime, nullable=True)

    user = relationship('User', back_populates='checklist_items')
    task = relationship('ChecklistTask', back_populates='user_items')

    def __repr__(self) -> str:
        return f'<UserChecklistItem user={self.user_id} task={self.task_id} complete={self.is_complete}>'
