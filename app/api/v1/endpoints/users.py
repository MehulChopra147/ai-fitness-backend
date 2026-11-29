"""
User profile endpoints — prefix: /user  (matches frontend /api/user/*)
"""

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database.session import get_db
from app.models.models import User, UserProfile
from app.schemas.schemas import (
    UserResponse, UserProfileUpdate, UserProfileResponse,
    OnboardingRequest, BaseResponse,
)
from app.core.dependencies import get_current_user
from app.services.ai_service import ai_service
from app.services.redis_service import redis_service
from app.utils.file_upload import upload_file

router = APIRouter(prefix="/user", tags=["User Profile"])
