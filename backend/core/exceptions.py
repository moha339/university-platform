"""
Custom exception handler for DRF
Standardizes API error responses across the platform
"""

from rest_framework.views import exception_handler
from rest_framework.response import Response
import logging

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Custom exception handler that returns standardized response format
    """
    response = exception_handler(exc, context)
    
    if response is not None:
        # Standardize error response format
        custom_response_data = {
            'success': False,
            'data': None,
            'message': 'An error occurred',
            'errors': response.data,
        }
        response.data = custom_response_data
    else:
        # Log unexpected errors
        logger.error(f"Unhandled exception: {exc}", exc_info=True)
        return Response({
            'success': False,
            'data': None,
            'message': 'Internal server error',
            'errors': None,
        }, status=500)
    
    return response


class APIException(Exception):
    """Base exception for API errors"""
    def __init__(self, message, status_code=400, errors=None):
        self.message = message
        self.status_code = status_code
        self.errors = errors or {}
        super().__init__(self.message)
