from sqlalchemy import (
    Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Enum
)
from sqlalchemy.orm import relationship
from app.extensions import db


class GymListing(db.Model):
    __tablename__ = 'gym_listings'

    id = Column(Integer, primary_key=True)
    slug = Column(String(200), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    address = Column(String(300))
    city = Column(String(100), default='Newcastle')
    postcode = Column(String(20))
    facilities = Column(Text)           # JSON array
    membership_options = Column(Text)   # JSON: [{name, duration, price_gbp, notes}]
    website_url = Column(String(255))
    is_active = Column(Boolean, default=True)
    data_source = Column(Enum('sample', 'admin'), default='sample')

    enquiries = relationship('GymEnquiry', back_populates='gym', cascade='all,delete-orphan')

    def __repr__(self) -> str:
        return f'<GymListing {self.name}>'


class GymEnquiry(db.Model):
    __tablename__ = 'gym_enquiries'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    gym_id = Column(Integer, ForeignKey('gym_listings.id', ondelete='CASCADE'), nullable=False)
    membership_option = Column(String(100))
    message = Column(Text)
    status = Column(Enum('pending', 'contacted', 'closed'), default='pending')
    created_at = Column(DateTime, server_default=db.func.now())

    user = relationship('User', back_populates='gym_enquiries')
    gym = relationship('GymListing', back_populates='enquiries')

    def __repr__(self) -> str:
        return f'<GymEnquiry user={self.user_id} gym={self.gym_id}>'
