from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from sqlalchemy.orm import relationship
from app.extensions import db


class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    email = Column(String(254), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum('student', 'admin'), default='student', nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, server_default=db.func.now())
    updated_at = Column(DateTime, server_default=db.func.now(), onupdate=db.func.now())

    # Relationships
    profile = relationship('Profile', back_populates='user', uselist=False, cascade='all,delete-orphan')
    checklist_items = relationship('UserChecklistItem', back_populates='user', cascade='all,delete-orphan')
    notifications = relationship('Notification', back_populates='user', cascade='all,delete-orphan')
    housing_favourites = relationship('HousingFavourite', back_populates='user', cascade='all,delete-orphan')
    viewing_requests = relationship('ViewingRequest', back_populates='user', cascade='all,delete-orphan')
    kit_orders = relationship('KitOrder', back_populates='user', cascade='all,delete-orphan')
    grocery_orders = relationship('GroceryOrder', back_populates='user', cascade='all,delete-orphan')
    rsvps = relationship('EventRsvp', back_populates='user', cascade='all,delete-orphan')
    support_tickets = relationship('SupportTicket', back_populates='user', cascade='all,delete-orphan')
    audit_logs = relationship('AuditLog', back_populates='user', cascade='all,delete-orphan')
    gym_enquiries = relationship('GymEnquiry', back_populates='user', cascade='all,delete-orphan')
    travel_enquiries = relationship('TravelEnquiry', back_populates='user', cascade='all,delete-orphan')

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    @property
    def display_name(self) -> str:
        if self.profile and self.profile.display_name:
            return self.profile.display_name
        return self.email.split('@')[0]

    @property
    def initials(self) -> str:
        name = self.display_name
        parts = name.split()
        result = ''.join(p[0] for p in parts[:2]).upper()
        return result or 'S'

    def __repr__(self) -> str:
        return f'<User {self.email}>'
