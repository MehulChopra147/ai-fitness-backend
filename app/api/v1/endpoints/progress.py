"""
Progress endpoints — prefix: /progress
Matches frontend: /api/progress/summary, /api/progress/log, /api/progress/weight,
                  /api/progress/measurements, /api/progress/photos, /api/progress/photos/upload
"""

from uuid import UUID
from typing import List, Optional
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database.session import get_db
from app.models.models import User, UserProfile, ProgressLog, ProgressPhoto, AIRecommendation
from app.schemas.schemas import (
    ProgressLogCreate, ProgressLogResponse,
    ProgressSummaryResponse, RecommendationResponse, BaseResponse,
)
from app.core.dependencies import get_current_user
from app.services.ai_service import ai_service
from app.utils.file_upload import upload_file

router = APIRouter(prefix="/progress", tags=["Progress"])


@router.post("/log", response_model=ProgressLogResponse, status_code=201)
async def log_progress(
    payload: ProgressLogCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    log = ProgressLog(user_id=current_user.id, **payload.model_dump(exclude_unset=True))
    db.add(log)
    await db.commit()
    await db.refresh(log)
    return log
