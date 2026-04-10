"""
Django admin configuration for all apps
Register models to make them visible in Django admin dashboard
"""

from django.contrib import admin
from .models import User, UserProfile, Role, Permission, RolePermission, UserRole


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['email', 'first_name', 'last_name', 'is_active', 'is_staff', 'created_at']
    list_filter = ['is_active', 'is_staff', 'created_at']
    search_fields = ['email', 'first_name', 'last_name']
    ordering = ['-created_at']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user_email', 'gender', 'nationality', 'created_at']
    list_filter = ['gender', 'nationality']
    search_fields = ['user__email']
    
    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = 'User Email'


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']


@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):
    list_display = ['codename', 'name', 'module']
    list_filter = ['module']
    search_fields = ['codename', 'name']


@admin.register(RolePermission)
class RolePermissionAdmin(admin.ModelAdmin):
    list_display = ['role', 'permission', 'created_at']
    list_filter = ['role', 'created_at']
    search_fields = ['role__name', 'permission__codename']


@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ['user_email', 'role', 'assigned_at', 'assigned_by_email']
    list_filter = ['role', 'assigned_at']
    search_fields = ['user__email', 'role__name']
    
    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = 'User'
    
    def assigned_by_email(self, obj):
        return obj.assigned_by.email if obj.assigned_by else '-'
    assigned_by_email.short_description = 'Assigned By'
