from sqlalchemy import (
    Column, Integer, String, Text, Boolean, Date, DateTime,
    Numeric, ForeignKey, Enum
)
from sqlalchemy.orm import relationship
from app.extensions import db


class TransitInfo(db.Model):
    __tablename__ = 'transit_info'

    id = Column(Integer, primary_key=True)
    slug = Column(String(200), unique=True, nullable=False, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    pass_type = Column(String(100))
    provider = Column(String(100))
    student_price_gbp = Column(Numeric(10, 2))
    standard_price_gbp = Column(Numeric(10, 2))
    validity = Column(String(50))
    purchase_url = Column(String(255))
    city = Column(String(100))
    is_active = Column(Boolean, default=True)
    data_source = Column(Enum('sample', 'manual'), default='sample')

    def __repr__(self) -> str:
        return f'<TransitInfo {self.title}>'


class TravelEnquiry(db.Model):
    __tablename__ = 'travel_enquiries'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    enquiry_type = Column(Enum('airport_transfer', 'city_pass', 'tour'), nullable=False)
    airport = Column(String(100))
    arrival_date = Column(Date)
    arrival_time = Column(String(10))
    destination = Column(String(200))
    passengers = Column(Integer, default=1)
    notes = Column(Text)
    status = Column(Enum('pending', 'confirmed', 'cancelled'), default='pending')
    is_demo = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=db.func.now())

    user = relationship('User', back_populates='travel_enquiries')

    def __repr__(self) -> str:
        return f'<TravelEnquiry {self.enquiry_type} user={self.user_id}>'
