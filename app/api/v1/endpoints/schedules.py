"""
Schedule endpoints — prefix: /schedule  (matches frontend /api/schedule/*)
"""

from uuid import UUID
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.database.session import get_db
from app.models.models import User, UserProfile, Schedule, ScheduleEvent
from app.schemas.schemas import (
    ScheduleGenerateRequest, ScheduleResponse,
    ScheduleEventResponse, ScheduleEventUpdate, BaseResponse,
)
from app.core.dependencies import get_current_user
from app.services.ai_service import ai_service

router = APIRouter(prefix="/schedule", tags=["Schedule"])
