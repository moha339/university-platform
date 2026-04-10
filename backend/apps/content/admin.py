"""
Django admin configuration for Content app
"""

from django.contrib import admin
from .models import Page, Banner, FAQ, Testimonial, SiteSettings, SiteSection


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ['title_en', 'slug', 'is_published', 'show_in_footer', 'updated_at']
    list_filter = ['is_published', 'show_in_footer', 'updated_at']
    search_fields = ['title_en', 'title_ar', 'slug']
    ordering = ['-updated_at']


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ['title_en', 'order', 'is_active']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title_en', 'title_ar']
    ordering = ['order']


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ['question_en', 'category', 'is_visible', 'order']
    list_filter = ['category', 'is_visible']
    search_fields = ['question_en', 'question_ar']
    ordering = ['category', 'order']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['author_name', 'rating', 'university', 'is_visible', 'order']
    list_filter = ['rating', 'is_visible', 'university']
    search_fields = ['author_name', 'content_en', 'content_ar']
    ordering = ['order']


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['site_name_en', 'updated_at']
    readonly_fields = ['updated_at']


@admin.register(SiteSection)
class SiteSectionAdmin(admin.ModelAdmin):
    list_display = ['key', 'section_type', 'order', 'is_visible']
    list_filter = ['section_type', 'is_visible']
    search_fields = ['key', 'title_en', 'title_ar']
    ordering = ['order']
