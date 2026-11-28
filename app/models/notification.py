from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.extensions import db


class Notification(db.Model):
    __tablename__ = 'notifications'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    title = Column(String(200), nullable=False)
    body = Column(Text)
    category = Column(String(50))  # housing, order, event, system
    is_read = Column(Boolean, default=False)
    action_url = Column(String(255))
    created_at = Column(DateTime, server_default=db.func.now())

    user = relationship('User', back_populates='notifications')

    def __repr__(self) -> str:
        return f'<Notification {self.title} user={self.user_id}>'
