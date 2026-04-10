"""
Django admin configuration for Notifications app
"""

from django.contrib import admin
from .models import ContactInquiry, Notification, AuditLog


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject_en', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'email', 'subject_en', 'subject_ar']
    readonly_fields = ['created_at', 'responded_at']
    ordering = ['-created_at']


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['recipient_email', 'notification_type', 'is_read', 'created_at']
    list_filter = ['notification_type', 'is_read', 'created_at']
    search_fields = ['recipient__email', 'title_en', 'title_ar']
    readonly_fields = ['created_at']
    
    def recipient_email(self, obj):
        return obj.recipient.email
    recipient_email.short_description = 'Recipient'


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ['user_email', 'action', 'module', 'object_type', 'timestamp']
    list_filter = ['action', 'module', 'timestamp']
    search_fields = ['user__email', 'object_type']
    readonly_fields = ['timestamp', 'user', 'action', 'module', 'object_type', 'object_id', 'changes']
    ordering = ['-timestamp']
    
    def user_email(self, obj):
        return obj.user.email if obj.user else 'System'
    user_email.short_description = 'User'
    
    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False
