"""
Blog serializers
"""
from rest_framework import serializers
from .models import BlogPost


class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = [
            'id', 'title_en', 'title_ar', 'slug_en', 'slug_ar', 'excerpt_en', 'excerpt_ar',
            'content_en', 'content_ar', 'featured_image', 'meta_description_en', 'meta_description_ar',
            'category', 'tags', 'author', 'status', 'published_at', 'views', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'views']
