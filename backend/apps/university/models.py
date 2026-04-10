"""
University app models
Universities, Programs, and related information
"""

from django.db import models
from django.contrib.postgres.fields import ArrayField
from django.utils.translation import gettext_lazy as _
from django.core.validators import URLValidator, MinValueValidator
import json


class University(models.Model):
    """
    University model with multilingual support
    """
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('featured', 'Featured'),
    ]
    
    STUDY_LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('ar', 'Arabic'),
        ('both', 'Both English & Arabic'),
    ]
    
    DEGREE_LEVEL_CHOICES = [
        ('bachelor', 'Bachelor'),
        ('master', 'Master'),
        ('phd', 'PhD'),
        ('diploma', 'Diploma'),
        ('certificate', 'Certificate'),
    ]
    
    # Basic Info
    name_en = models.CharField(max_length=255)
    name_ar = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    
    # Images
    logo = models.ImageField(upload_to='universities/logos/')
    cover_image = models.ImageField(upload_to='universities/covers/')
    
    # Description
    description_short_en = models.CharField(max_length=500)
    description_short_ar = models.CharField(max_length=500)
    description_full_en = models.TextField()
    description_full_ar = models.TextField()
    
    # Location
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    address = models.TextField(blank=True, null=True)
    map_latitude = models.FloatField(null=True, blank=True)
    map_longitude = models.FloatField(null=True, blank=True)
    
    # Details
    website_url = models.URLField(validators=[URLValidator()], blank=True, null=True)
    tuition_details_en = models.TextField(blank=True, null=True)
    tuition_details_ar = models.TextField(blank=True, null=True)
    study_language = models.CharField(max_length=10, choices=STUDY_LANGUAGE_CHOICES, default='en')
    available_degree_levels = models.JSONField(default=list, help_text="List of available degree levels")
    
    # Admission & Requirements
    application_deadline = models.DateField(null=True, blank=True)
    admission_requirements_en = models.TextField(blank=True, null=True)
    admission_requirements_ar = models.TextField(blank=True, null=True)
    scholarship_info_en = models.TextField(blank=True, null=True)
    scholarship_info_ar = models.TextField(blank=True, null=True)
    
    # SEO
    meta_description_en = models.CharField(max_length=160, blank=True, null=True)
    meta_description_ar = models.CharField(max_length=160, blank=True, null=True)
    
    # Admin
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, related_name='universities_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = _('University')
        verbose_name_plural = _('Universities')
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['country', 'city']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return self.name_en


class Program(models.Model):
    """
    Academic program/major offered by a university
    """
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('featured', 'Featured'),
    ]
    
    DEGREE_LEVEL_CHOICES = [
        ('bachelor', 'Bachelor'),
        ('master', 'Master'),
        ('phd', 'PhD'),
        ('diploma', 'Diploma'),
    ]
    
    # Basic Info
    university = models.ForeignKey(University, on_delete=models.CASCADE, related_name='programs')
    name_en = models.CharField(max_length=255)
    name_ar = models.CharField(max_length=255)
    slug = models.SlugField()
    
    # Program Details
    degree_level = models.CharField(max_length=20, choices=DEGREE_LEVEL_CHOICES)
    specialization_category = models.CharField(max_length=100, help_text="e.g., Engineering, Business, Medicine")
    duration_months = models.IntegerField(validators=[MinValueValidator(1)])
    
    # Financial
    tuition_fees = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    tuition_currency = models.CharField(max_length=3, default='USD')
    
    # Study Details
    study_language = models.CharField(max_length=10, choices=[('en', 'English'), ('ar', 'Arabic'), ('both', 'Both')])
    
    # Intake & Deadlines
    intake_periods = models.JSONField(default=list, help_text="List of intake dates (e.g., ['2025-09-01', '2026-01-15'])")
    application_deadline = models.DateField(null=True, blank=True)
    
    # Description & Info
    overview_en = models.TextField()
    overview_ar = models.TextField()
    career_opportunities_en = models.TextField(blank=True, null=True)
    career_opportunities_ar = models.TextField(blank=True, null=True)
    requirements_en = models.TextField(blank=True, null=True)
    requirements_ar = models.TextField(blank=True, null=True)
    
    # SEO
    meta_description_en = models.CharField(max_length=160, blank=True, null=True)
    meta_description_ar = models.CharField(max_length=160, blank=True, null=True)
    
    # Admin
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, related_name='programs_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('university', 'slug')
        ordering = ['-created_at']
        verbose_name = _('Program')
        verbose_name_plural = _('Programs')
        indexes = [
            models.Index(fields=['university', 'status']),
            models.Index(fields=['degree_level']),
            models.Index(fields=['specialization_category']),
        ]
    
    def __str__(self):
        return f"{self.name_en} - {self.university.name_en}"


class ProgramRequiredDocument(models.Model):
    """
    Required documents for a specific program
    """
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
    
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='required_documents')
    document_type = models.CharField(max_length=50, choices=DOCUMENT_TYPES)
    document_type_en = models.CharField(max_length=100, blank=True)
    document_type_ar = models.CharField(max_length=100, blank=True)
    is_optional = models.BooleanField(default=False)
    description_en = models.TextField(blank=True)
    description_ar = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('program', 'document_type')
        verbose_name = _('Required Document')
        verbose_name_plural = _('Required Documents')
    
    def __str__(self):
        return f"{self.program.name_en} - {self.get_document_type_display()}"


class UniversityGallery(models.Model):
    """
    Gallery images for universities
    """
    university = models.ForeignKey(University, on_delete=models.CASCADE, related_name='gallery')
    image = models.ImageField(upload_to='universities/gallery/')
    caption_en = models.CharField(max_length=255, blank=True)
    caption_ar = models.CharField(max_length=255, blank=True)
    order = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = _('University Gallery')
        verbose_name_plural = _('University Galleries')
    
    def __str__(self):
        return f"{self.university.name_en} - Image #{self.order}"
