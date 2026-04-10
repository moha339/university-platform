"""
Django admin configuration for Blog app
"""

from django.contrib import admin
from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title_en', 'author_email', 'category', 'status', 'published_at', 'views']
    list_filter = ['status', 'category', 'published_at', 'created_at']
    search_fields = ['title_en', 'title_ar', 'excerpt_en', 'excerpt_ar']
    readonly_fields = ['created_at', 'updated_at', 'views', 'slug_en', 'slug_ar']
    ordering = ['-published_at', '-created_at']
    
    fieldsets = (
        ('Content', {
            'fields': ('title_en', 'title_ar', 'slug_en', 'slug_ar', 'excerpt_en', 'excerpt_ar')
        }),
        ('Details', {
            'fields': ('content_en', 'content_ar', 'featured_image', 'category', 'tags')
        }),
        ('SEO', {
            'fields': ('meta_description_en', 'meta_description_ar'),
            'classes': ('collapse',)
        }),
        ('Publishing', {
            'fields': ('author', 'status', 'published_at'),
        }),
        ('Stats', {
            'fields': ('views',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def author_email(self, obj):
        return obj.author.email if obj.author else '-'
    author_email.short_description = 'Author'
