from sqlalchemy import (
    Column, Integer, String, Text, Boolean, Date, DateTime,
    Numeric, ForeignKey, Enum
)
from sqlalchemy.orm import relationship
from app.extensions import db


class KitCategory(db.Model):
    __tablename__ = 'kit_categories'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    slug = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(Text)
    emoji = Column(String(10))
    sort_order = Column(Integer, default=0)

    items = relationship('KitItem', back_populates='category', cascade='all,delete-orphan')

    def __repr__(self) -> str:
        return f'<KitCategory {self.name}>'


class KitItem(db.Model):
    __tablename__ = 'kit_items'

    id = Column(Integer, primary_key=True)
    category_id = Column(Integer, ForeignKey('kit_categories.id', ondelete='CASCADE'), nullable=False)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    price_gbp = Column(Numeric(10, 2), nullable=False)
    stock_qty = Column(Integer, default=0)
    is_available = Column(Boolean, default=True)
    image_path = Column(String(255))
    data_source = Column(Enum('sample', 'admin'), default='sample')

    category = relationship('KitCategory', back_populates='items')
    order_items = relationship('KitOrderItem', back_populates='item')

    def __repr__(self) -> str:
        return f'<KitItem {self.name}>'


class KitOrder(db.Model):
    __tablename__ = 'kit_orders'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    status = Column(Enum('draft', 'submitted', 'confirmed', 'delivered', 'cancelled'), default='draft', nullable=False)
    delivery_address = Column(Text)
    delivery_date = Column(Date)
    delivery_window = Column(String(50))
    total_gbp = Column(Numeric(10, 2), default=0)
    is_demo = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=db.func.now())
    updated_at = Column(DateTime, server_default=db.func.now(), onupdate=db.func.now())

    user = relationship('User', back_populates='kit_orders')
    items = relationship('KitOrderItem', back_populates='order', cascade='all,delete-orphan')

    def __repr__(self) -> str:
        return f'<KitOrder {self.id} status={self.status}>'


class KitOrderItem(db.Model):
    __tablename__ = 'kit_order_items'

    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey('kit_orders.id', ondelete='CASCADE'), nullable=False)
    item_id = Column(Integer, ForeignKey('kit_items.id', ondelete='RESTRICT'), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    unit_price_gbp = Column(Numeric(10, 2), nullable=False)

    order = relationship('KitOrder', back_populates='items')
    item = relationship('KitItem', back_populates='order_items')

    def __repr__(self) -> str:
        return f'<KitOrderItem order={self.order_id} item={self.item_id} qty={self.quantity}>'
