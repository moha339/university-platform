"""
Blog app models
Blog posts and categories
"""

from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
import markdown


class BlogPost(models.Model):
    """
    Blog post with multilingual support
    """
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]
    
    # Content
    title_en = models.CharField(max_length=500)
    title_ar = models.CharField(max_length=500)
    slug_en = models.SlugField(unique=True, default='')
    slug_ar = models.SlugField(unique=True, default='')
    
    excerpt_en = models.CharField(max_length=500)
    excerpt_ar = models.CharField(max_length=500)
    
    content_en = models.TextField()
    content_ar = models.TextField()
    
    # Media
    featured_image = models.ImageField(upload_to='blog/%Y/%m/')
    
    # Meta
    meta_description_en = models.CharField(max_length=160, blank=True)
    meta_description_ar = models.CharField(max_length=160, blank=True)
    
    # Organization
    category = models.CharField(max_length=100, help_text="e.g., Admissions Tips, Student Life, etc.")
    tags = models.CharField(max_length=500, blank=True, help_text="Comma-separated tags")
    
    # Status & Tracking
    author = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, related_name='blog_posts')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    published_at = models.DateTimeField(null=True, blank=True)
    views = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-published_at', '-created_at']
        verbose_name = _('Blog Post')
        verbose_name_plural = _('Blog Posts')
        indexes = [
            models.Index(fields=['status', 'published_at']),
            models.Index(fields=['category']),
        ]
    
    def __str__(self):
        return self.title_en
    
    def save(self, *args, **kwargs):
        # Auto-generate slugs if not provided
        if not self.slug_en:
            self.slug_en = slugify(self.title_en)
        if not self.slug_ar:
            self.slug_ar = slugify(self.title_ar)
        super().save(*args, **kwargs)
    
    def get_content_en_html(self):
        """Convert markdown content to HTML"""
        return markdown.markdown(self.content_en)
    
    def get_content_ar_html(self):
        """Convert markdown content to HTML"""
        return markdown.markdown(self.content_ar)
