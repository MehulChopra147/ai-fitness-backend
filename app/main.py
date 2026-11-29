"""
AI Fitness Coach Platform — FastAPI Application Entry Point
Backend APIs are developed separately using FastAPI.
Frontend is built with React + Lovable AI and consumes these REST APIs.
"""

import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from loguru import logger
import os

from app.core.config import settings
from app.database.session import init_db
from app.services.redis_service import redis_service
from app.api.v1.router import api_router


# ─── LIFESPAN ───

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"🚀 Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    await init_db()
    logger.info("✅ Database ready")
    yield
    await redis_service.close()
    logger.info("👋 Shutdown complete")


# ─── RATE LIMITER ───

limiter = Limiter(key_func=get_remote_address)


# ─── APP ───

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
## AI Fitness Coach Platform API

Production-grade backend for the AI Fitness Coach Platform.

### Features
- 🔐 JWT Authentication with refresh token rotation
- 🏋️ AI-powered personalized workout plan generation
- 🥗 AI-powered diet & meal plan generation  
- 🤖 Conversational AI fitness coach
- 📅 Smart adaptive schedule planner
- 📊 Progress tracking & analytics
- 💡 AI-generated recommendations
- 👑 Admin dashboard

### Tech Stack
FastAPI · PostgreSQL · SQLAlchemy · Redis · Google Gemini 2.5 Flash (FREE) · ChromaDB
    """,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
