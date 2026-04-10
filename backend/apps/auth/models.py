"""
Auth app models
User, UserProfile, Role, Permission models with multilingual support
"""

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
import json


class User(AbstractUser):
    """
    Extended User model with additional fields
    """
    LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('ar', 'العربية (Arabic)'),
    ]
    
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    preferred_language = models.CharField(max_length=2, choices=LANGUAGE_CHOICES, default='en')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_login_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = _('User')
        verbose_name_plural = _('Users')
    
    def __str__(self):
        return f"{self.email} ({self.first_name} {self.last_name})"


class UserProfile(models.Model):
    """
    Extended user profile with additional information
    """
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    NATIONALITY_CHOICES = [
        ('US', 'United States'),
        ('AE', 'United Arab Emirates'),
        ('EG', 'Egypt'),
        ('SA', 'Saudi Arabia'),
        ('QA', 'Qatar'),
        ('KW', 'Kuwait'),
        # Add more countries as needed
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, null=True)
    nationality = models.CharField(max_length=2, choices=NATIONALITY_CHOICES, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    postal_code = models.CharField(max_length=20, blank=True, null=True)
    profile_photo = models.ImageField(upload_to='users/%Y/%m/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('User Profile')
        verbose_name_plural = _('User Profiles')
    
    def __str__(self):
        return f"Profile of {self.user.email}"


class Role(models.Model):
    """
    Role for role-based access control
    """
    ROLE_CHOICES = [
        ('super_admin', 'Super Administrator'),
        ('content_manager', 'Content Manager'),
        ('admissions_officer', 'Admissions Officer'),
        ('reviewer', 'Document Reviewer'),
        ('support_staff', 'Support Staff'),
        ('student', 'Student'),
    ]
    
    name = models.CharField(max_length=50, unique=True, choices=ROLE_CHOICES)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('Role')
        verbose_name_plural = _('Roles')
        ordering = ['name']
    
    def __str__(self):
        return self.get_name_display()


class Permission(models.Model):
    """
    Fine-grained permissions for role-based access control
    """
    PERMISSION_CHOICES = [
        # User management
        ('user_create', 'Create Users'),
        ('user_edit', 'Edit Users'),
        ('user_delete', 'Delete Users'),
        ('user_list', 'List Users'),
        
        # University management
        ('university_create', 'Create Universities'),
        ('university_edit', 'Edit Universities'),
        ('university_delete', 'Delete Universities'),
        ('university_list', 'List Universities'),
        
        # Program management
        ('program_create', 'Create Programs'),
        ('program_edit', 'Edit Programs'),
        ('program_delete', 'Delete Programs'),
        ('program_list', 'List Programs'),
        
        # Application management
        ('application_view', 'View Applications'),
        ('application_review', 'Review Applications'),
        ('application_approve', 'Approve Applications'),
        ('application_reject', 'Reject Applications'),
        ('application_export', 'Export Applications'),
        
        # Document management
        ('document_view', 'View Documents'),
        ('document_approve', 'Approve Documents'),
        ('document_reject', 'Reject Documents'),
        
        # Content management
        ('page_create', 'Create Pages'),
        ('page_edit', 'Edit Pages'),
        ('page_delete', 'Delete Pages'),
        ('page_list', 'List Pages'),
        
        # Website branding
        ('theme_edit', 'Edit Theme'),
        ('settings_edit', 'Edit Settings'),
        
        # Blog management
        ('blog_create', 'Create Blog Posts'),
        ('blog_edit', 'Edit Blog Posts'),
        ('blog_delete', 'Delete Blog Posts'),
        ('blog_list', 'List Blog Posts'),
        
        # Inquiries
        ('inquiry_view', 'View Inquiries'),
        ('inquiry_respond', 'Respond to Inquiries'),
    ]
    
    codename = models.CharField(max_length=100, unique=True, choices=PERMISSION_CHOICES)
    name = models.CharField(max_length=255)
    module = models.CharField(max_length=50, help_text="Module this permission belongs to")
    
    class Meta:
        verbose_name = _('Permission')
        verbose_name_plural = _('Permissions')
        ordering = ['module', 'codename']
    
    def __str__(self):
        return f"{self.get_codename_display()} ({self.module})"


class RolePermission(models.Model):
    """
    Junction table linking roles and permissions
    """
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='permissions')
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('role', 'permission')
        verbose_name = _('Role Permission')
        verbose_name_plural = _('Role Permissions')
    
    def __str__(self):
        return f"{self.role.name} - {self.permission.codename}"


class UserRole(models.Model):
    """
    Junction table linking users and roles
    Allows a user to have multiple roles
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_roles')
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    assigned_at = models.DateTimeField(auto_now_add=True)
    assigned_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='assigned_roles')
    
    class Meta:
        unique_together = ('user', 'role')
        verbose_name = _('User Role')
        verbose_name_plural = _('User Roles')
    
    def __str__(self):
        return f"{self.user.email} - {self.role.name}"
