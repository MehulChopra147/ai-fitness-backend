"""
Pydantic v2 schemas for all API endpoints.
Organized by domain: Auth, User, Workout, Diet, Progress, Chat, Schedule, Admin.
"""

from datetime import datetime
from typing import Optional, List, Any, Dict
from uuid import UUID
from pydantic import BaseModel, EmailStr, field_validator, model_validator, Field

from app.models.models import (
    UserRole, Gender, FitnessGoal, ActivityLevel, DietType,
    WorkoutExperience, WorkoutLocation, ExerciseCategory, MealType, DayOfWeek
)


# ═══════════════════ BASE ═══════════════════

class BaseResponse(BaseModel):
    message: str = "Success"
    success: bool = True


class PaginationMeta(BaseModel):
    page: int
    per_page: int
    total: int
    total_pages: int


# ═══════════════════ AUTH ═══════════════════

class RegisterRequest(BaseModel):
    email: EmailStr
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=8, max_length=100)
    full_name: Optional[str] = Field(default=None, max_length=100)

    @field_validator("username")
    @classmethod
    def username_alphanumeric(cls, v: str) -> str:
        if not v.replace("_", "").replace("-", "").isalnum():
            raise ValueError("Username must be alphanumeric (underscores/hyphens allowed)")
        return v.lower()

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain at least one digit")
        return v


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int  # seconds
