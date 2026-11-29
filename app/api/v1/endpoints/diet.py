"""
Diet endpoints — prefix: /diet
Matches frontend: /api/diet/generate, /api/diet/today, /api/diet/week,
                  /api/diet/grocery, /api/diet/log, /api/diet/replace-meal
"""

from uuid import UUID
from typing import List, Optional
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.database.session import get_db
from app.models.models import User, UserProfile, DietPlan, Meal, MealFoodItem, FoodItem
from app.schemas.schemas import (
    DietGenerateRequest, DietPlanResponse, MealResponse,
    FoodItemResponse, BaseResponse,
)
from app.core.dependencies import get_current_user
from app.services.ai_service import ai_service
from loguru import logger

router = APIRouter(prefix="/diet", tags=["Diet & Nutrition"])


async def _get_active_plan(user_id, db):
    result = await db.execute(
        select(DietPlan)
        .options(selectinload(DietPlan.meals))
        .where(DietPlan.user_id == user_id, DietPlan.is_active == True)
        .order_by(DietPlan.created_at.desc())
    )
    return result.scalar_one_or_none()
