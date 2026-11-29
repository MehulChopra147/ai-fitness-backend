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
