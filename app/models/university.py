from sqlalchemy import Column, Integer, String, Boolean
from app.extensions import db


class University(db.Model):
    __tablename__ = 'universities'

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    slug = Column(String(200), unique=True, nullable=False, index=True)
    city = Column(String(100))
    website_url = Column(String(255))
    is_active = Column(Boolean, default=True, nullable=False)

    def __repr__(self) -> str:
        return f'<University {self.name}>'
