"""
File upload and storage service
"""

import os
import uuid
from pathlib import Path
from typing import Tuple, Optional
from app.utils.logger import setup_logger
from app.utils.config import settings
from app.utils.file_handlers import (
    validate_file_size,
    validate_file_type,
    generate_filename,
    get_file_path,
)

logger = setup_logger(__name__)


class FileUploadService:
    """Handle file uploads and storage"""
    
    @staticmethod
    def initialize():
        """Initialize upload directory"""
        Path(settings.UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
        logger.info(f"Upload directory ready: {settings.UPLOAD_DIR}")
    
    @staticmethod
    async def save_file(file_content: bytes, original_filename: str) -> Tuple[bool, str, Optional[str]]:
        """
        Save uploaded file
        
        Returns:
            Tuple[success: bool, filepath: str, error: Optional[str]]
        """
        try:
            # Validate
            if not validate_file_type(original_filename):
                error = f"Invalid file type. Allowed: {settings.ALLOWED_RESUME_TYPES}"
                logger.warning(f"File validation failed: {error}")
                return False, "", error
            
            if not validate_file_size(len(file_content)):
                error = f"File too large. Max size: {settings.MAX_FILE_SIZE} bytes"
                logger.warning(f"File size validation failed: {error}")
                return False, "", error
            
            # Generate safe filename
            filename = generate_filename(original_filename)
            filepath = get_file_path(filename)
            
            # Save file
            with open(filepath, "wb") as f:
                f.write(file_content)
            
            logger.info(f"File saved successfully: {filepath}")
            return True, filepath, None
            
        except Exception as e:
            error = f"Failed to save file: {str(e)}"
            logger.error(error, exc_info=True)
            return False, "", error
    
    @staticmethod
    def read_file(filepath: str) -> Tuple[bool, Optional[bytes], Optional[str]]:
        """
        Read file from storage
        
        Returns:
            Tuple[success: bool, content: Optional[bytes], error: Optional[str]]
        """
        try:
            if not os.path.exists(filepath):
                error = f"File not found: {filepath}"
                logger.warning(error)
                return False, None, error
            
            with open(filepath, "rb") as f:
                content = f.read()
            
            logger.info(f"File read successfully: {filepath}")
            return True, content, None
            
        except Exception as e:
            error = f"Failed to read file: {str(e)}"
            logger.error(error, exc_info=True)
            return False, None, error
    
    @staticmethod
    def delete_file(filepath: str) -> bool:
        """Delete file from storage"""
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
                logger.info(f"File deleted: {filepath}")
                return True
        except Exception as e:
            logger.error(f"Failed to delete file {filepath}: {e}")
        return False
