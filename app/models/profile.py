from sqlalchemy import Column, Integer, String, Text, Boolean, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.extensions import db


class Profile(db.Model):
    __tablename__ = 'profiles'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), unique=True, nullable=False)
    display_name = Column(String(100), nullable=False)
    university = Column(String(200))
    course = Column(String(200))
    city = Column(String(100), default='Newcastle')
    arrival_date = Column(Date)
    bio = Column(Text)
    language_preference = Column(String(10), default='en')
    dietary_preference = Column(String(50))
    accessibility_needs = Column(Text)
    notify_events = Column(Boolean, default=True)
    notify_housing = Column(Boolean, default=True)
    notify_orders = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=db.func.now())
    updated_at = Column(DateTime, server_default=db.func.now(), onupdate=db.func.now())

    user = relationship('User', back_populates='profile')

    def __repr__(self) -> str:
        return f'<Profile {self.display_name}>'
