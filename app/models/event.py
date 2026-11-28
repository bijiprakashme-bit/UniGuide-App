from sqlalchemy import (
    Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Enum, UniqueConstraint
)
from sqlalchemy.orm import relationship
from app.extensions import db


class Event(db.Model):
    __tablename__ = 'events'

    id = Column(Integer, primary_key=True)
    slug = Column(String(200), unique=True, nullable=False, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    event_date = Column(DateTime, nullable=False)
    venue = Column(String(200))
    city = Column(String(100), default='Newcastle')
    category = Column(String(50))  # cultural, workshop, mixer, trip, etc
    capacity = Column(Integer)
    host_id = Column(Integer, ForeignKey('users.id', ondelete='SET NULL'), nullable=True)
    is_active = Column(Boolean, default=True)
    data_source = Column(Enum('sample', 'admin'), default='sample')
    created_at = Column(DateTime, server_default=db.func.now())
    updated_at = Column(DateTime, server_default=db.func.now(), onupdate=db.func.now())

    host = relationship('User', foreign_keys=[host_id])
    rsvps = relationship('EventRsvp', back_populates='event', cascade='all,delete-orphan')

    @property
    def rsvp_count(self) -> int:
        return len([r for r in self.rsvps if r.status == 'confirmed'])

    @property
    def spots_left(self) -> int:
        return max(0, (self.capacity or 999) - self.rsvp_count)

    def __repr__(self) -> str:
        return f'<Event {self.title}>'


class EventRsvp(db.Model):
    __tablename__ = 'event_rsvps'
    __table_args__ = (UniqueConstraint('user_id', 'event_id'),)

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    event_id = Column(Integer, ForeignKey('events.id', ondelete='CASCADE'), nullable=False)
    status = Column(Enum('confirmed', 'cancelled'), default='confirmed', nullable=False)
    created_at = Column(DateTime, server_default=db.func.now())
    updated_at = Column(DateTime, server_default=db.func.now(), onupdate=db.func.now())

    user = relationship('User', back_populates='rsvps')
    event = relationship('Event', back_populates='rsvps')

    def __repr__(self) -> str:
        return f'<EventRsvp user={self.user_id} event={self.event_id} status={self.status}>'
