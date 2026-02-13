import enum
from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Enum, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.db.session import Base


class Role(str, enum.Enum):
    student = "student"
    instructor = "instructor"
    center_admin = "center_admin"
    platform_admin = "platform_admin"
    support = "support"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    phone = Column(String(20), unique=True, nullable=True)
    hashed_password = Column(String(255), nullable=False)
    role = Column(Enum(Role), nullable=False, default=Role.student)
    is_active = Column(Boolean, default=True)
    mfa_enabled = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title_ar = Column(String(255), nullable=False)
    title_en = Column(String(255), nullable=False)
    description_ar = Column(Text, nullable=True)
    description_en = Column(Text, nullable=True)
    course_type = Column(String(30), nullable=False)  # self_learning|online_live|offline
    category = Column(String(30), nullable=False)  # qudurat|tahsili
    price_sar = Column(Float, nullable=False, default=0)
    seat_limit = Column(Integer, nullable=True)
    center_id = Column(Integer, ForeignKey("centers.id"), nullable=True)


class Enrollment(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    status = Column(String(30), nullable=False, default="active")
    progress_pct = Column(Float, nullable=False, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)


class ContentItem(Base):
    __tablename__ = "content_items"

    id = Column(Integer, primary_key=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    title = Column(String(255), nullable=False)
    content_type = Column(String(30), nullable=False)  # video|document|quiz
    oss_key = Column(String(500), nullable=True)


class Assessment(Base):
    __tablename__ = "assessments"

    id = Column(Integer, primary_key=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    title = Column(String(255), nullable=False)
    timed_minutes = Column(Integer, nullable=False, default=60)


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    amount_sar = Column(Float, nullable=False)
    provider = Column(String(30), nullable=False)  # mada|visa|mastercard|apple_pay|stc_pay|urpay
    status = Column(String(20), nullable=False, default="pending")
    transaction_ref = Column(String(100), nullable=True)


class Center(Base):
    __tablename__ = "centers"

    id = Column(Integer, primary_key=True)
    name_ar = Column(String(255), nullable=False)
    name_en = Column(String(255), nullable=False)
    city = Column(String(100), nullable=False)
    gender_policy = Column(String(30), nullable=True)
