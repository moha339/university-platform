"""
Content serializers
"""
from rest_framework import serializers
from .models import Page, Banner, FAQ, Testimonial, SiteSettings, SiteSection


class PageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Page
        fields = ['id', 'slug', 'title_en', 'title_ar', 'content_en', 'content_ar', 'meta_description_en', 'meta_description_ar', 'is_published']


class BannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Banner
        fields = ['id', 'title_en', 'title_ar', 'description_en', 'description_ar', 'image', 'cta_text_en', 'cta_text_ar', 'cta_url', 'order']


class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = ['id', 'question_en', 'question_ar', 'answer_en', 'answer_ar', 'category', 'order']


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = ['id', 'author_name', 'author_title_en', 'author_title_ar', 'university', 'program', 'content_en', 'content_ar', 'rating', 'author_image', 'order']


class SiteSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSettings
        fields = [
            'id', 'site_name_en', 'site_name_ar', 'tagline_en', 'tagline_ar',
            'logo', 'favicon', 'primary_color', 'secondary_color', 'accent_color',
            'font_family', 'email', 'phone', 'whatsapp', 'address_en', 'address_ar',
            'facebook_url', 'twitter_url', 'linkedin_url', 'instagram_url', 'youtube_url',
            'footer_text_en', 'footer_text_ar', 'updated_at'
        ]


class SiteSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSection
        fields = ['id', 'key', 'section_type', 'title_en', 'title_ar', 'content_en', 'content_ar', 'image', 'data', 'order', 'is_visible']
