from sqlalchemy import (
    Column, Integer, String, Text, Boolean, Date, DateTime,
    Numeric, ForeignKey, Enum, UniqueConstraint
)
from sqlalchemy.orm import relationship
from app.extensions import db


class HousingListing(db.Model):
    __tablename__ = 'housing_listings'

    id = Column(Integer, primary_key=True)
    slug = Column(String(200), unique=True, nullable=False, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    address = Column(String(300))
    area = Column(String(100))
    city = Column(String(100), default='Newcastle')
    postcode = Column(String(20))
    room_type = Column(Enum('studio', 'ensuite', 'shared', 'house_share'), nullable=False)
    rent_pcm = Column(Numeric(10, 2), nullable=False)
    bedrooms = Column(Integer, default=1)
    bathrooms = Column(Integer, default=1)
    amenities = Column(Text)   # JSON array stored as text
    images = Column(Text)      # JSON array of image paths
    available_from = Column(Date)
    available_to = Column(Date)
    is_verified = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_by_id = Column(Integer, ForeignKey('users.id', ondelete='SET NULL'), nullable=True)
    data_source = Column(Enum('sample', 'admin', 'live_provider'), default='sample')
    created_at = Column(DateTime, server_default=db.func.now())
    updated_at = Column(DateTime, server_default=db.func.now(), onupdate=db.func.now())

    created_by = relationship('User', foreign_keys=[created_by_id])
    favourites = relationship('HousingFavourite', back_populates='listing', cascade='all,delete-orphan')
    viewing_requests = relationship('ViewingRequest', back_populates='listing', cascade='all,delete-orphan')

    def __repr__(self) -> str:
        return f'<HousingListing {self.title}>'


class HousingFavourite(db.Model):
    __tablename__ = 'housing_favourites'
    __table_args__ = (UniqueConstraint('user_id', 'listing_id'),)

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    listing_id = Column(Integer, ForeignKey('housing_listings.id', ondelete='CASCADE'), nullable=False)
    created_at = Column(DateTime, server_default=db.func.now())

    user = relationship('User', back_populates='housing_favourites')
    listing = relationship('HousingListing', back_populates='favourites')

    def __repr__(self) -> str:
        return f'<HousingFavourite user={self.user_id} listing={self.listing_id}>'


class ViewingRequest(db.Model):
    __tablename__ = 'viewing_requests'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    listing_id = Column(Integer, ForeignKey('housing_listings.id', ondelete='CASCADE'), nullable=False)
    preferred_date = Column(Date)
    message = Column(Text)
    status = Column(Enum('pending', 'confirmed', 'declined', 'cancelled'), default='pending', nullable=False)
    created_at = Column(DateTime, server_default=db.func.now())
    updated_at = Column(DateTime, server_default=db.func.now(), onupdate=db.func.now())

    user = relationship('User', back_populates='viewing_requests')
    listing = relationship('HousingListing', back_populates='viewing_requests')

    def __repr__(self) -> str:
        return f'<ViewingRequest user={self.user_id} listing={self.listing_id} status={self.status}>'
