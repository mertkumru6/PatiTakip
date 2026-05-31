from datetime import datetime, timezone
from typing import List, Optional
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from sqlalchemy import Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app import db

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(64), index=True, unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), index=True, unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(256), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))

    # İlişkiler
    cats: Mapped[List["Cat"]] = relationship(back_populates="owner", cascade="all, delete-orphan")
    inventory_items: Mapped[List["Inventory"]] = relationship(back_populates="owner", cascade="all, delete-orphan")

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'


class Cat(db.Model):
    __tablename__ = 'cats'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(64), nullable=False)
    age: Mapped[Optional[int]] = mapped_column(Integer)
    breed: Mapped[Optional[str]] = mapped_column(String(64))
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)

    # İlişkiler
    owner: Mapped["User"] = relationship(back_populates="cats")

    def __repr__(self):
        return f'<Cat {self.name}>'


class Inventory(db.Model):
    __tablename__ = 'inventory'

    id: Mapped[int] = mapped_column(primary_key=True)
    item_name: Mapped[str] = mapped_column(String(128), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    item_type: Mapped[Optional[str]] = mapped_column(String(64))
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)

    # İlişkiler
    owner: Mapped["User"] = relationship(back_populates="inventory_items")

    def __repr__(self):
        return f'<Inventory {self.item_name}: {self.quantity}>'

from app import login_manager

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

