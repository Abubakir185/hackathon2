from config import db
from datetime import datetime
from flask_login import UserMixin

class User(db.Model, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(255), nullable=False)
    contact = db.Column(db.String(120), nullable=True)
    email = db.Column(db.String(120), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    items = db.relationship("Item", back_populates="reporter")


class Item(db.Model):
    __tablename__ = "items"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=True)
    category = db.Column(db.String(50), nullable=True)
    status = db.Column(db.String(20), default="found")
    location_text = db.Column(db.String(120), nullable=True)
    image_path = db.Column(db.String(255), nullable=True)
    reported_at = db.Column(db.DateTime, default=datetime.utcnow)

    reported_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    reporter = db.relationship("User", back_populates="items")


class Category(db.Model):
    __tablename__ = "category"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
