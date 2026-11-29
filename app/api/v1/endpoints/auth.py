"""
Authentication endpoints — prefix: /auth
Frontend calls: /api/auth/login, /api/auth/register, etc.
"""

from datetime import datetime, timezone, timedelta
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update

from app.database.session import get_db
from app.models.models import User, UserProfile, RefreshToken
from app.schemas.schemas import (
    RegisterRequest, LoginRequest, TokenResponse, RefreshTokenRequest,
    ForgotPasswordRequest, ResetPasswordRequest, ChangePasswordRequest,
    UserResponse, BaseResponse, AuthResponse, AuthTokens,
)
from app.core.security import (
    get_password_hash, verify_password,
    create_access_token, create_refresh_token,
    create_password_reset_token, verify_password_reset_token,
)
from app.core.config import settings
from app.core.dependencies import get_current_user
from app.services.redis_service import redis_service
from loguru import logger

router = APIRouter(prefix="/auth", tags=["Authentication"])
