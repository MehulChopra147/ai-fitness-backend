"""
Workout endpoints — prefix: /workouts
Matches frontend: /api/workouts/generate, /api/workouts/today, /api/workouts/week,
                  /api/workouts/history, /api/workouts/{id}/complete
"""

from uuid import UUID
from typing import List, Optional
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.database.session import get_db
from app.models.models import (
    User, UserProfile, WorkoutPlan, WorkoutSession,
    WorkoutExercise, Exercise, WorkoutCompletionLog,
)
from app.schemas.schemas import (
    WorkoutGenerateRequest, WorkoutPlanResponse,
    WorkoutLogRequest, BaseResponse, ExerciseResponse,
)
from app.core.dependencies import get_current_user
from app.services.ai_service import ai_service
from loguru import logger

router = APIRouter(prefix="/workouts", tags=["Workouts"])
