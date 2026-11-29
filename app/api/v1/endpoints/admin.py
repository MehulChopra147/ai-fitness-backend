"""
Admin endpoints — prefix: /admin
Matches frontend: /api/admin/users, /api/admin/workouts, /api/admin/foods,
                  /api/admin/analytics, /api/admin/notifications
"""

from uuid import UUID
from typing import List, Optional
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.database.session import get_db
from app.models.models import User, WorkoutPlan, DietPlan, ChatMessage, Exercise, FoodItem, Notification
from app.schemas.schemas import (
    AdminUserResponse, AdminStatsResponse,
    ExerciseCreate, ExerciseResponse,
    FoodItemCreate, FoodItemResponse,
    BaseResponse,
)
from app.core.dependencies import require_admin

router = APIRouter(prefix="/admin", tags=["Admin"])
