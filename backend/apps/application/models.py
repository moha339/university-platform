"""
Application app models
Student applications and document management
"""

from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import FileExtensionValidator
import json


class Application(models.Model):
    """
    Student application for a program
    """
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('pending_documents', 'Pending Documents'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('withdrawn', 'Withdrawn'),
    ]
    
    # Student & Program
    applicant = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='applications')
    university = models.ForeignKey('university.University', on_delete=models.CASCADE, related_name='applications')
    program = models.ForeignKey('university.Program', on_delete=models.CASCADE, related_name='applications')
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # Application Data
    personal_info = models.JSONField(default=dict, help_text="First name, last name, date of birth, etc.")
    contact_info = models.JSONField(default=dict, help_text="Email, phone, address")
    nationality = models.CharField(max_length=100, blank=True)
    education_background = models.JSONField(default=dict, help_text="Previous education, GPA, etc.")
    notes_en = models.TextField(blank=True, null=True)
    notes_ar = models.TextField(blank=True, null=True)
    
    # Admin Information
    admin_notes = models.TextField(blank=True, null=True)
    reviewed_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_applications')
    
    # Tracking
    created_at = models.DateTimeField(auto_now_add=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ('applicant', 'program')  # One application per program per student
        verbose_name = _('Application')
        verbose_name_plural = _('Applications')
        indexes = [
            models.Index(fields=['applicant', 'status']),
            models.Index(fields=['university', 'status']),
            models.Index(fields=['submitted_at']),
        ]
    
    def __str__(self):
        return f"{self.applicant.email} - {self.program.name_en}"


class Document(models.Model):
    """
    Document uploaded by applicant
    """
    STATUS_CHOICES = [
        ('pending_review', 'Pending Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('requested_reupload', 'Re-upload Requested'),
    ]
    
    DOCUMENT_TYPES = [
        ('passport', 'Passport/ID'),
        ('certificate', 'Academic Certificate'),
        ('transcript', 'Transcript'),
        ('language_cert', 'Language Certificate'),
        ('cv', 'CV/Resume'),
        ('photo', 'Personal Photo'),
        ('recommendation', 'Recommendation Letter'),
        ('statement', 'Statement of Purpose'),
        ('other', 'Other'),
    ]
    
    # Relationships
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='documents')
    uploaded_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, related_name='uploaded_documents')
    
    # File Details
    document_type = models.CharField(max_length=50, choices=DOCUMENT_TYPES)
    original_filename = models.CharField(max_length=255)
    stored_filename = models.CharField(max_length=255, unique=True)
    file = models.FileField(upload_to='uploads/documents/%Y/%m/')
    file_size = models.BigIntegerField(help_text="File size in bytes")
    mime_type = models.CharField(max_length=100)
    
    # Status & Review
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending_review')
    admin_comment_en = models.TextField(blank=True, null=True)
    admin_comment_ar = models.TextField(blank=True, null=True)
    
    # Tracking
    upload_date = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    reviewed_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_documents')
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-upload_date']
        verbose_name = _('Document')
        verbose_name_plural = _('Documents')
        indexes = [
            models.Index(fields=['application', 'document_type']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return f"{self.application.applicant.email} - {self.get_document_type_display()}"


class DocumentReview(models.Model):
    """
    Audit trail for document reviews
    Tracks who reviewed what and when
    """
    REVIEW_ACTIONS = [
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('requested_reupload', 'Requested Re-upload'),
    ]
    
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='reviews')
    reviewed_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, related_name='document_reviews')
    action = models.CharField(max_length=20, choices=REVIEW_ACTIONS)
    comment_en = models.TextField(blank=True, null=True)
    comment_ar = models.TextField(blank=True, null=True)
    
    reviewed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-reviewed_at']
        verbose_name = _('Document Review')
        verbose_name_plural = _('Document Reviews')
    
    def __str__(self):
        return f"{self.document.stored_filename} - {self.get_action_display()}"
