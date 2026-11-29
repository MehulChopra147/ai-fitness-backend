"""
File upload utility: supports local storage and AWS S3.
"""

import os
import uuid
import aiofiles
from pathlib import Path
from app.core.config import settings
from loguru import logger
