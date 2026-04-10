"""
Django admin configuration for University app
"""

from django.contrib import admin
from .models import University, Program, ProgramRequiredDocument, UniversityGallery


@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ['name_en', 'country', 'city', 'status', 'created_at']
    list_filter = ['status', 'country', 'created_at']
    search_fields = ['name_en', 'name_ar', 'country', 'city']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name_en', 'name_ar', 'slug', 'logo', 'cover_image')
        }),
        ('Description', {
            'fields': ('description_short_en', 'description_short_ar', 'description_full_en', 'description_full_ar')
        }),
        ('Location', {
            'fields': ('country', 'city', 'address', 'map_latitude', 'map_longitude')
        }),
        ('Details', {
            'fields': ('website_url', 'tuition_details_en', 'tuition_details_ar', 'study_language', 'available_degree_levels')
        }),
        ('Admission', {
            'fields': ('application_deadline', 'admission_requirements_en', 'admission_requirements_ar', 'scholarship_info_en', 'scholarship_info_ar')
        }),
        ('SEO & Status', {
            'fields': ('meta_description_en', 'meta_description_ar', 'status')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ['name_en', 'university', 'degree_level', 'specialization_category', 'status', 'created_at']
    list_filter = ['status', 'degree_level', 'specialization_category', 'university', 'created_at']
    search_fields = ['name_en', 'name_ar', 'specialization_category']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']


@admin.register(ProgramRequiredDocument)
class ProgramRequiredDocumentAdmin(admin.ModelAdmin):
    list_display = ['program', 'document_type', 'is_optional']
    list_filter = ['document_type', 'is_optional']
    search_fields = ['program__name_en', 'document_type']


@admin.register(UniversityGallery)
class UniversityGalleryAdmin(admin.ModelAdmin):
    list_display = ['university', 'order', 'created_at']
    list_filter = ['university', 'created_at']
    ordering = ['order']
