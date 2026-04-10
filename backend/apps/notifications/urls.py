"""
Notifications app URLs
"""
from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'notifications'

router = DefaultRouter()
router.register(r'inquiries', views.ContactInquiryViewSet, basename='inquiry')
router.register(r'notifications', views.NotificationViewSet, basename='notification')

urlpatterns = router.urls

urlpatterns += [
    path('audit-logs/', views.AuditLogListView.as_view(), name='audit_logs'),
]
