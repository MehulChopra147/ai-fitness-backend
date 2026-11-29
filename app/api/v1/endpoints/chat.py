"""
Chat endpoints — prefix: /chat
Matches frontend: /api/chat/message, /api/chat/history,
                  /api/chat/sessions/{id}, /api/chat/suggestions
"""

from uuid import UUID
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.database.session import get_db
from app.models.models import User, UserProfile, ChatSession, ChatMessage
from app.schemas.schemas import (
    ChatMessageCreate, ChatResponse, ChatSessionResponse,
    ChatMessageResponse, BaseResponse,
)
from app.core.dependencies import get_current_user
from app.services.ai_service import ai_service
from loguru import logger

router = APIRouter(prefix="/chat", tags=["AI Chat"])
