"""
Django admin configuration for Application app
"""

from django.contrib import admin
from .models import Application, Document, DocumentReview


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['applicant_email', 'program', 'status', 'submitted_at', 'created_at']
    list_filter = ['status', 'university', 'created_at']
    search_fields = ['applicant__email', 'program__name_en', 'university__name_en']
    readonly_fields = ['created_at', 'submitted_at', 'updated_at']
    
    def applicant_email(self, obj):
        return obj.applicant.email
    applicant_email.short_description = 'Applicant'
    
    fieldsets = (
        ('Application Info', {
            'fields': ('applicant', 'university', 'program', 'status')
        }),
        ('Personal Information', {
            'fields': ('personal_info', 'contact_info', 'nationality', 'education_background')
        }),
        ('Application Notes', {
            'fields': ('notes_en', 'notes_ar')
        }),
        ('Admin Review', {
            'fields': ('admin_notes', 'reviewed_by'),
            'classes': {'collapse'}
        }),
        ('Timestamps', {
            'fields': ('created_at', 'submitted_at', 'updated_at'),
            'classes': {'collapse'}
        }),
    )


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ['applicant_email', 'document_type', 'status', 'upload_date']
    list_filter = ['status', 'document_type', 'upload_date']
    search_fields = ['application__applicant__email', 'original_filename']
    readonly_fields = ['upload_date', 'updated_at', 'stored_filename', 'file_size']
    
    def applicant_email(self, obj):
        return obj.application.applicant.email
    applicant_email.short_description = 'Applicant'


@admin.register(DocumentReview)
class DocumentReviewAdmin(admin.ModelAdmin):
    list_display = ['document_filename', 'action', 'reviewed_by_email', 'reviewed_at']
    list_filter = ['action', 'reviewed_at']
    search_fields = ['document__stored_filename', 'reviewed_by__email']
    readonly_fields = ['reviewed_at']
    
    def document_filename(self, obj):
        return obj.document.original_filename
    document_filename.short_description = 'Document'
    
    def reviewed_by_email(self, obj):
        return obj.reviewed_by.email if obj.reviewed_by else '-'
    reviewed_by_email.short_description = 'Reviewed By'
