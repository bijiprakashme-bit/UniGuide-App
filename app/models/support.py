from sqlalchemy import (
    Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Enum
)
from sqlalchemy.orm import relationship
from app.extensions import db


class SupportTicket(db.Model):
    __tablename__ = 'support_tickets'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    subject = Column(String(200), nullable=False)
    body = Column(Text, nullable=False)
    category = Column(String(50))  # housing, groceries, kits, general, etc
    status = Column(Enum('open', 'in_review', 'resolved', 'closed'), default='open', nullable=False)
    created_at = Column(DateTime, server_default=db.func.now())
    updated_at = Column(DateTime, server_default=db.func.now(), onupdate=db.func.now())

    user = relationship('User', back_populates='support_tickets')
    replies = relationship('TicketReply', back_populates='ticket', cascade='all,delete-orphan')

    def __repr__(self) -> str:
        return f'<SupportTicket {self.subject} status={self.status}>'


class TicketReply(db.Model):
    __tablename__ = 'ticket_replies'

    id = Column(Integer, primary_key=True)
    ticket_id = Column(Integer, ForeignKey('support_tickets.id', ondelete='CASCADE'), nullable=False)
    author_id = Column(Integer, ForeignKey('users.id', ondelete='SET NULL'), nullable=True)
    body = Column(Text, nullable=False)
    is_staff = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=db.func.now())

    ticket = relationship('SupportTicket', back_populates='replies')
    author = relationship('User', foreign_keys=[author_id])

    def __repr__(self) -> str:
        return f'<TicketReply ticket={self.ticket_id} staff={self.is_staff}>'
