from sqlalchemy import (
    Column, Integer, String, Text, Boolean, DateTime,
    Numeric, ForeignKey, Enum, UniqueConstraint
)
from sqlalchemy.orm import relationship
from app.extensions import db


class FinanceGuide(db.Model):
    __tablename__ = 'finance_guides'

    id = Column(Integer, primary_key=True)
    slug = Column(String(200), unique=True, nullable=False, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    category = Column(String(50))  # bank_setup, documents, visa, council_tax, nhs
    content = Column(Text)
    sort_order = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)

    progress_records = relationship('UserFinanceProgress', back_populates='guide', cascade='all,delete-orphan')

    def __repr__(self) -> str:
        return f'<FinanceGuide {self.title}>'


class UserFinanceProgress(db.Model):
    __tablename__ = 'user_finance_progress'
    __table_args__ = (UniqueConstraint('user_id', 'guide_id'),)

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    guide_id = Column(Integer, ForeignKey('finance_guides.id', ondelete='CASCADE'), nullable=False)
    is_complete = Column(Boolean, default=False)

    guide = relationship('FinanceGuide', back_populates='progress_records')

    def __repr__(self) -> str:
        return f'<UserFinanceProgress user={self.user_id} guide={self.guide_id}>'
