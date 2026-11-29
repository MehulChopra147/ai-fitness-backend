"""
Security utilities: JWT token creation/validation, password hashing.
"""

import bcrypt
from datetime import datetime, timedelta, timezone
from typing import Optional, Union
from jose import JWTError, jwt
from app.core.config import settings
