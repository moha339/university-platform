"""
Middleware for logging, CORS, and error handling
"""

import json
import logging
from django.utils.deprecation import MiddlewareMixin
from django.http import JsonResponse

logger = logging.getLogger(__name__)


class AuditLoggingMiddleware(MiddlewareMixin):
    """
    Logs all requests and responses for audit trail
    Tracks user actions, IP addresses, and modifications
    """
    
    # HTTP methods that modify data
    MUTATION_METHODS = ['POST', 'PUT', 'PATCH', 'DELETE']
    
    # Endpoints to exclude from logging (e.g., health checks)
    EXCLUDED_PATHS = ['/health/', '/status/']
    
    def should_log_request(self, request):
        """Determine if request should be logged"""
        for path in self.EXCLUDED_PATHS:
            if request.path.startswith(path):
                return False
        return True
    
    def process_request(self, request):
        """Log incoming request"""
        if self.should_log_request(request):
            request.start_time = __import__('time').time()
            
            # Log mutation requests in detail
            if request.method in self.MUTATION_METHODS:
                try:
                    body = request.body.decode('utf-8')
                    if body:
                        request.request_body = json.loads(body)
                except:
                    request.request_body = None
        
        return None
    
    def process_response(self, request, response):
        """Log response and duration"""
        if self.should_log_request(request):
            duration = __import__('time').time() - getattr(request, 'start_time', __import__('time').time())
            
            user_id = request.user.id if request.user.is_authenticated else None
            
            log_data = {
                'method': request.method,
                'path': request.path,
                'status_code': response.status_code,
                'duration_ms': round(duration * 1000, 2),
                'user_id': user_id,
                'ip_address': self.get_client_ip(request),
            }
            
            # Log mutations to database
            if request.method in self.MUTATION_METHODS and request.user.is_authenticated:
                self.create_audit_log(request, response, log_data)
            
            logger.info(json.dumps(log_data))
        
        return response
    
    @staticmethod
    def get_client_ip(request):
        """Extract client IP address from request"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
    
    @staticmethod
    def create_audit_log(request, response, log_data):
        """
        Create audit log record in database
        This is called only for data-modifying requests
        """
        try:
            from apps.notifications.models import AuditLog
            
            AuditLog.objects.create(
                user=request.user,
                action=request.method,
                module=request.path.split('/')[3] if len(request.path.split('/')) > 3 else 'unknown',
                object_type=request.path.split('/')[4] if len(request.path.split('/')) > 4 else 'unknown',
                object_id=request.path.split('/')[-1] if request.path.split('/')[-1].isdigit() else None,
                changes=getattr(request, 'request_body', {}),
            )
        except Exception as e:
            logger.error(f"Failed to create audit log: {str(e)}")


class ErrorResponseMiddleware(MiddlewareMixin):
    """
    Standardizes error responses across the platform
    """
    def process_exception(self, request, exception):
        """Handle unexpected exceptions"""
        logger.error(f"Unhandled exception in {request.path}", exc_info=exception)
        
        return JsonResponse({
            'success': False,
            'data': None,
            'message': 'An internal error occurred. Please try again later.',
            'errors': None,
        }, status=500)
