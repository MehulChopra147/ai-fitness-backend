"""
All SQLAlchemy ORM models for the AI Fitness Coach Platform.
Normalized PostgreSQL schema with relationships, indexes, and audit timestamps.
"""

import uuid
from datetime import datetime
from enum import Enum as PyEnum
from typing import Optional, List

from sqlalchemy import (
    String, Integer, Float, Boolean, Text, DateTime,
    ForeignKey, Enum, JSON, Index, func
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base


# ─────────────────── ENUMS ───────────────────

class UserRole(str, PyEnum):
    USER = "user"
    ADMIN = "admin"
    TRAINER = "trainer"


class Gender(str, PyEnum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"
