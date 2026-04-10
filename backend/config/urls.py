"""
URL Configuration for university admissions platform
Main routing for all API endpoints and static files
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # API Documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    
    # API Routes
    path('api/v1/auth/', include('apps.auth.urls')),
    path('api/v1/universities/', include('apps.university.urls')),
    path('api/v1/applications/', include('apps.application.urls')),
    path('api/v1/content/', include('apps.content.urls')),
    path('api/v1/blog/', include('apps.blog.urls')),
    path('api/v1/notifications/', include('apps.notifications.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    
    # Debug toolbar
    if 'debug_toolbar' in settings.INSTALLED_APPS:
        urlpatterns.append(path('__debug__/', include('debug_toolbar.urls')))

# Custom admin site customization
admin.site.site_header = 'University Admissions Admin'
admin.site.site_title = 'Admin Portal'
admin.site.index_title = 'Welcome to Admin Dashboard'
