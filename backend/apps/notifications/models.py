"""
Notifications app models
Email notifications, contact inquiries, and audit logs
"""

from django.db import models
from django.utils.translation import gettext_lazy as _


class ContactInquiry(models.Model):
    """
    Contact form submissions from visitors
    """
    STATUS_CHOICES = [
        ('new', 'New'),
        ('read', 'Read'),
        ('responded', 'Responded'),
        ('closed', 'Closed'),
    ]
    
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject_en = models.CharField(max_length=255)
    subject_ar = models.CharField(max_length=255, blank=True)
    message_en = models.TextField()
    message_ar = models.TextField(blank=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    
    created_at = models.DateTimeField(auto_now_add=True)
    responded_at = models.DateTimeField(null=True, blank=True)
    responded_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = _('Contact Inquiry')
        verbose_name_plural = _('Contact Inquiries')
        indexes = [
            models.Index(fields=['status', 'created_at']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.subject_en}"


class Notification(models.Model):
    """
    In-app notifications for users
    """
    NOTIFICATION_TYPES = [
        ('application_submitted', 'Application Submitted'),
        ('application_under_review', 'Application Under Review'),
        ('document_requested', 'Document Requested'),
        ('application_approved', 'Application Approved'),
        ('application_rejected', 'Application Rejected'),
        ('document_approved', 'Document Approved'),
        ('document_rejected', 'Document Rejected'),
        ('new_application', 'New Application (Admin)'),
        ('admin_message', 'Admin Message'),
    ]
    
    recipient = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='notifications')
    title_en = models.CharField(max_length=255)
    title_ar = models.CharField(max_length=255)
    message_en = models.TextField()
    message_ar = models.TextField()
    
    notification_type = models.CharField(max_length=50, choices=NOTIFICATION_TYPES)
    related_object_id = models.IntegerField(null=True, blank=True, help_text="ID of related application/document")
    
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = _('Notification')
        verbose_name_plural = _('Notifications')
        indexes = [
            models.Index(fields=['recipient', 'is_read']),
        ]
    
    def __str__(self):
        return f"{self.recipient.email} - {self.title_en}"


class AuditLog(models.Model):
    """
    Audit trail for admin actions
    Tracks all modifications to critical data
    """
    ACTIONS = [
        ('create', 'Create'),
        ('update', 'Update'),
        ('delete', 'Delete'),
        ('approve', 'Approve'),
        ('reject', 'Reject'),
    ]
    
    user = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, related_name='audit_logs')
    action = models.CharField(max_length=20, choices=ACTIONS)
    module = models.CharField(max_length=50, help_text="e.g., university, program, application")
    object_type = models.CharField(max_length=50, help_text="Type of object affected")
    object_id = models.IntegerField(null=True, blank=True)
    changes = models.JSONField(default=dict, help_text="Data that was changed")
    
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name = _('Audit Log')
        verbose_name_plural = _('Audit Logs')
        indexes = [
            models.Index(fields=['user', 'action']),
            models.Index(fields=['module', 'timestamp']),
        ]
    
    def __str__(self):
        return f"{self.user.email} - {self.get_action_display()} {self.module}/{self.object_id}"
