"""
File handling utilities
"""

import os
import uuid
from pathlib import Path
from typing import Optional
from app.utils.config import settings


def create_upload_directory():
    """Create upload directory if it doesn't exist"""
    Path(settings.UPLOAD_DIR).mkdir(parents=True, exist_ok=True)


def validate_file_size(file_size: int) -> bool:
    """Validate file size"""
    return file_size <= settings.MAX_FILE_SIZE


def validate_file_type(filename: str) -> bool:
    """Validate file type"""
    file_ext = filename.split('.')[-1].lower()
    return file_ext in settings.ALLOWED_RESUME_TYPES


def get_file_path(filename: str) -> str:
    """Get full file path for uploaded file"""
    return os.path.join(settings.UPLOAD_DIR, filename)


def generate_filename(original_filename: str) -> str:
    """Generate unique filename"""
    file_ext = original_filename.split('.')[-1]
    unique_name = f"{uuid.uuid4()}.{file_ext}"
    return unique_name


def delete_file(filepath: str) -> bool:
    """Delete file if it exists"""
    try:
        if os.path.exists(filepath):
            os.remove(filepath)
            return True
    except Exception:
        pass
    return False


def ensure_upload_dir():
    """Ensure upload directory exists"""
    try:
        create_upload_directory()
    except Exception as e:
        from app.utils.logger import setup_logger
        logger = setup_logger(__name__)
        logger.error(f"Failed to create upload directory: {e}")
