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
