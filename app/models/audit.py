from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.extensions import db


class AuditLog(db.Model):
    __tablename__ = 'audit_logs'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='SET NULL'), nullable=True)
    action = Column(String(100), nullable=False)
    resource_type = Column(String(50))
    resource_id = Column(Integer, nullable=True)
    ip_address = Column(String(45))
    created_at = Column(DateTime, server_default=db.func.now())

    user = relationship('User', back_populates='audit_logs')

    def __repr__(self) -> str:
        return f'<AuditLog action={self.action} user={self.user_id}>'
