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
