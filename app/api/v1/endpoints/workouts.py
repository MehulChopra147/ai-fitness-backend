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


def _profile_to_dict(profile: UserProfile) -> dict:
    return {
        "age": profile.age,
        "gender": profile.gender.value if profile.gender else None,
        "height_cm": profile.height_cm,
        "weight_kg": profile.weight_kg,
        "fitness_goal": profile.fitness_goal.value if profile.fitness_goal else None,
        "activity_level": profile.activity_level.value if profile.activity_level else None,
        "workout_experience": profile.workout_experience.value if profile.workout_experience else None,
        "workout_location": profile.workout_location.value if profile.workout_location else "home",
        "available_equipment": profile.available_equipment or [],
        "medical_conditions": profile.medical_conditions or [],
        "injuries": profile.injuries or [],
        "workout_days_per_week": profile.workout_days_per_week or 4,
        "workout_duration_minutes": profile.workout_duration_minutes or 45,
    }


async def _get_active_plan(user_id, db):
    result = await db.execute(
        select(WorkoutPlan)
        .options(
            selectinload(WorkoutPlan.sessions)
            .selectinload(WorkoutSession.exercises)
            .selectinload(WorkoutExercise.exercise)
        )
        .where(WorkoutPlan.user_id == user_id, WorkoutPlan.is_active == True)
        .order_by(WorkoutPlan.created_at.desc())
    )
    return result.scalar_one_or_none()
