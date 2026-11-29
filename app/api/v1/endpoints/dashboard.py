"""
Dashboard endpoints — prefix: /dashboard
Matches frontend: /api/dashboard/overview, /api/dashboard/insights
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from datetime import datetime, timedelta, timezone

from app.database.session import get_db
from app.models.models import User, UserProfile, ProgressLog, WorkoutCompletionLog, WorkoutPlan, DietPlan
from app.core.dependencies import get_current_user
from app.services.ai_service import ai_service

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])
