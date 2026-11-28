from sqlalchemy import (
    Column, Integer, String, Text, Boolean, Date, DateTime,
    Numeric, ForeignKey, Enum
)
from sqlalchemy.orm import relationship
from app.extensions import db


class GroceryCategory(db.Model):
    __tablename__ = 'grocery_categories'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    slug = Column(String(100), unique=True, nullable=False, index=True)
    emoji = Column(String(10))
    sort_order = Column(Integer, default=0)

    products = relationship('GroceryProduct', back_populates='category', cascade='all,delete-orphan')

    def __repr__(self) -> str:
        return f'<GroceryCategory {self.name}>'


class GroceryProduct(db.Model):
    __tablename__ = 'grocery_products'

    id = Column(Integer, primary_key=True)
    category_id = Column(Integer, ForeignKey('grocery_categories.id', ondelete='CASCADE'), nullable=False)
    name = Column(String(200), nullable=False)
    slug = Column(String(200), unique=True, nullable=False, index=True)
    description = Column(Text)
    price = Column(Numeric(10, 2), nullable=False)
    unit = Column(String(50))
    stock_qty = Column(Integer, default=0)
    is_available = Column(Boolean, default=True)
    dietary_tags = Column(String(200))
    image_path = Column(String(255))
    data_source = Column(Enum('sample', 'admin'), default='sample')
    created_at = Column(DateTime, server_default=db.func.now())
    updated_at = Column(DateTime, server_default=db.func.now(), onupdate=db.func.now())

    category = relationship('GroceryCategory', back_populates='products')
    order_items = relationship('GroceryOrderItem', back_populates='product')

    def __repr__(self) -> str:
        return f'<GroceryProduct {self.name}>'


class GroceryOrder(db.Model):
    __tablename__ = 'grocery_orders'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    status = Column(Enum('draft', 'submitted', 'confirmed', 'delivered', 'cancelled'), default='draft', nullable=False)
    delivery_address = Column(Text)
    delivery_date = Column(Date)
    total_gbp = Column(Numeric(10, 2), default=0)
    notes = Column(Text)
    is_demo = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=db.func.now())
    updated_at = Column(DateTime, server_default=db.func.now(), onupdate=db.func.now())

    user = relationship('User', back_populates='grocery_orders')
    items = relationship('GroceryOrderItem', back_populates='order', cascade='all,delete-orphan')

    def __repr__(self) -> str:
        return f'<GroceryOrder {self.id} status={self.status}>'


class GroceryOrderItem(db.Model):
    __tablename__ = 'grocery_order_items'

    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey('grocery_orders.id', ondelete='CASCADE'), nullable=False)
    product_id = Column(Integer, ForeignKey('grocery_products.id', ondelete='RESTRICT'), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    unit_price_gbp = Column(Numeric(10, 2), nullable=False)

    order = relationship('GroceryOrder', back_populates='items')
    product = relationship('GroceryProduct', back_populates='order_items')

    def __repr__(self) -> str:
        return f'<GroceryOrderItem order={self.order_id} product={self.product_id} qty={self.quantity}>'
