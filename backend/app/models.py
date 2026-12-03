from sqlalchemy import String, Integer, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, timezone
from .database import Base

def now(): return datetime.now(timezone.utc)

class Customer(Base):
    __tablename__ = "customers"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), index=True)
    email: Mapped[str] = mapped_column(String(180), unique=True, index=True)
    company: Mapped[str] = mapped_column(String(140), default="Independent")
    phone: Mapped[str] = mapped_column(String(40), default="")
    status: Mapped[str] = mapped_column(String(30), default="Active")
    segment: Mapped[str] = mapped_column(String(40), default="Growth")
    lifetime_value: Mapped[float] = mapped_column(Float, default=0)
    orders_count: Mapped[int] = mapped_column(Integer, default=0)
    source: Mapped[str] = mapped_column(String(60), default="Website")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    orders: Mapped[list["Order"]] = relationship(back_populates="customer", cascade="all, delete-orphan")

class Lead(Base):
    __tablename__ = "leads"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), index=True)
    email: Mapped[str] = mapped_column(String(180))
    company: Mapped[str] = mapped_column(String(140), default="")
    source: Mapped[str] = mapped_column(String(60), default="Website")
    stage: Mapped[str] = mapped_column(String(40), default="New")
    score: Mapped[int] = mapped_column(Integer, default=50)
    value: Mapped[float] = mapped_column(Float, default=0)
    owner: Mapped[str] = mapped_column(String(100), default="Alex Morgan")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)

class Deal(Base):
    __tablename__ = "deals"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(160))
    company: Mapped[str] = mapped_column(String(140))
    value: Mapped[float] = mapped_column(Float, default=0)
    stage: Mapped[str] = mapped_column(String(40), default="Discovery")
    probability: Mapped[int] = mapped_column(Integer, default=30)
    owner: Mapped[str] = mapped_column(String(100), default="Alex Morgan")
    expected_close: Mapped[str] = mapped_column(String(30), default="2026-12-30")

class Order(Base):
    __tablename__ = "orders"
    id: Mapped[int] = mapped_column(primary_key=True)
    order_number: Mapped[str] = mapped_column(String(40), unique=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"))
    total: Mapped[float] = mapped_column(Float)
    status: Mapped[str] = mapped_column(String(30), default="Processing")
    channel: Mapped[str] = mapped_column(String(40), default="WooCommerce")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    customer: Mapped[Customer] = relationship(back_populates="orders")

class Activity(Base):
    __tablename__ = "activities"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(180))
    detail: Mapped[str] = mapped_column(Text, default="")
    kind: Mapped[str] = mapped_column(String(40), default="Note")
    actor: Mapped[str] = mapped_column(String(100), default="Alex Morgan")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)

class Task(Base):
    __tablename__ = "tasks"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(180))
    due_date: Mapped[str] = mapped_column(String(30), default="2026-12-10")
    priority: Mapped[str] = mapped_column(String(20), default="Medium")
    completed: Mapped[bool] = mapped_column(Boolean, default=False)
    assignee: Mapped[str] = mapped_column(String(100), default="Alex Morgan")
