"""
Notifications serializers
"""
from rest_framework import serializers
from .models import ContactInquiry, Notification, AuditLog


class ContactInquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactInquiry
        fields = ['id', 'name', 'email', 'phone', 'subject_en', 'subject_ar', 'message_en', 'message_ar', 'status', 'created_at']
        read_only_fields = ['id', 'created_at', 'status']


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'title_en', 'title_ar', 'message_en', 'message_ar', 'notification_type', 'is_read', 'created_at']


class AuditLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditLog
        fields = ['id', 'user', 'action', 'module', 'object_type', 'object_id', 'changes', 'timestamp']
