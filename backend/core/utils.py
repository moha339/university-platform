"""
File upload utilities and validation
Handles secure file storage, validation, and organization
"""

import os
import hashlib
import mimetypes
from pathlib import Path
from django.conf import settings
from django.core.exceptions import ValidationError
from PIL import Image
import logging

logger = logging.getLogger(__name__)


def validate_file_upload(file, allowed_types=None, max_size=None):
    """
    Validate uploaded file
    
    Args:
        file: Django UploadedFile object
        allowed_types: List of allowed MIME types
        max_size: Maximum file size in bytes
    
    Raises:
        ValidationError if validation fails
    """
    if allowed_types is None:
        allowed_types = settings.ALLOWED_DOCUMENT_TYPES
    
    if max_size is None:
        max_size = settings.MAX_UPLOAD_SIZE
    
    # Check file size
    if file.size > max_size:
        raise ValidationError(
            f'File size {file.size / 1024 / 1024:.2f}MB exceeds maximum allowed size '
            f'{max_size / 1024 / 1024:.2f}MB'
        )
    
    # Check file type by extension
    file_ext = Path(file.name).suffix.lower().lstrip('.')
    
    if file_ext not in allowed_types:
        raise ValidationError(
            f'File type .{file_ext} is not allowed. Allowed types: {", ".join(allowed_types)}'
        )
    
    # Additional MIME type validation
    mime_type, _ = mimetypes.guess_type(file.name)
    if not mime_type:
        raise ValidationError('Unable to determine file type')
    
    return True


def generate_secure_filename(original_filename, user_id=None):
    """
    Generate a secure filename using hash
    Prevents directory traversal and filename injection attacks
    
    Args:
        original_filename: Original filename to hash
        user_id: Optional user ID to include in hash
    
    Returns:
        Safe filename with preserved extension
    """
    ext = Path(original_filename).suffix.lower()
    
    # Create hash of original filename + timestamp + user_id
    import time
    hash_input = f"{original_filename}{time.time()}{user_id or ''}"
    secure_name = hashlib.sha256(hash_input.encode()).hexdigest()
    
    return f"{secure_name}{ext}"


def organize_upload_path(folder, filename, user_id=None, application_id=None):
    """
    Organize file upload path structure
    
    Possible structures:
    - /uploads/users/{user_id}/profile/{filename}
    - /uploads/users/{user_id}/applications/{application_id}/{filename}
    - /uploads/universities/logos/{filename}
    - /uploads/blog/featured/{filename}
    
    Args:
        folder: Base folder (users, universities, blog, etc.)
        filename: Secure filename
        user_id: Optional user ID
        application_id: Optional application ID
    
    Returns:
        Relative path for storage
    """
    if folder == 'users' and user_id:
        return f'uploads/users/{user_id}/{filename}'
    elif folder == 'applications' and user_id and application_id:
        return f'uploads/users/{user_id}/applications/{application_id}/{filename}'
    elif folder == 'universities':
        return f'uploads/universities/logos/{filename}'
    elif folder == 'university_gallery':
        return f'uploads/universities/gallery/{filename}'
    elif folder == 'blog':
        return f'uploads/blog/featured/{filename}'
    else:
        return f'uploads/{folder}/{filename}'


def save_upload_file(file, folder, user_id=None, application_id=None):
    """
    Save uploaded file securely
    
    Args:
        file: Django UploadedFile object
        folder: Destination folder
        user_id: Optional user ID
        application_id: Optional application ID
    
    Returns:
        Path relative to MEDIA_ROOT
    """
    # Validate before saving
    validate_file_upload(file)
    
    # Generate secure filename
    secure_filename = generate_secure_filename(file.name, user_id)
    
    # Get organized path
    relative_path = organize_upload_path(folder, secure_filename, user_id, application_id)
    
    # Create full path
    full_path = settings.MEDIA_ROOT / relative_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Save file
    with open(full_path, 'wb+') as f:
        for chunk in file.chunks():
            f.write(chunk)
    
    logger.info(f"File saved: {relative_path} (user: {user_id})")
    
    return relative_path


def delete_upload_file(file_path):
    """
    Delete uploaded file
    
    Args:
        file_path: Relative path to file
    
    Returns:
        True if deleted successfully
    """
    full_path = settings.MEDIA_ROOT / file_path
    
    try:
        if full_path.exists():
            full_path.unlink()
            logger.info(f"File deleted: {file_path}")
            return True
    except Exception as e:
        logger.error(f"Error deleting file {file_path}: {str(e)}")
    
    return False


def get_upload_file_url(file_path):
    """
    Get public URL for uploaded file
    
    Args:
        file_path: Relative path to file
    
    Returns:
        Public URL to access file
    """
    return f"{settings.MEDIA_URL}{file_path}"


def optimize_image(file_path, max_width=1920, max_height=1080, quality=85):
    """
    Optimize image file (resize, compress)
    Used for university logos, covers, gallery images
    
    Args:
        file_path: Path to image file
        max_width: Maximum width
        max_height: Maximum height
        quality: JPEG quality (1-100)
    
    Returns:
        Optimized file path
    """
    full_path = settings.MEDIA_ROOT / file_path
    
    try:
        image = Image.open(full_path)
        
        # Convert RGBA to RGB (for JPEG)
        if image.mode in ('RGBA', 'LA', 'P'):
            rgb_image = Image.new('RGB', image.size, (255, 255, 255))
            rgb_image.paste(image, mask=image.split()[-1] if image.mode == 'RGBA' else None)
            image = rgb_image
        
        # Resize if necessary
        image.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
        
        # Save optimized image
        image.save(full_path, 'JPEG', quality=quality, optimize=True)
        
        logger.info(f"Image optimized: {file_path}")
        return True
    except Exception as e:
        logger.error(f"Error optimizing image {file_path}: {str(e)}")
        return False
