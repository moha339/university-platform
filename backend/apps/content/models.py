"""
Content app models
Pages, banners, site settings, FAQs, testimonials
"""

from django.db import models
from django.utils.translation import gettext_lazy as _


class SiteSettings(models.Model):
    """
    Global site configuration and branding
    """
    # Site Info
    site_name_en = models.CharField(max_length=255, default='University Admissions Platform')
    site_name_ar = models.CharField(max_length=255, default='منصة القبول الجامعي')
    tagline_en = models.CharField(max_length=500, blank=True)
    tagline_ar = models.CharField(max_length=500, blank=True)
    
    # Branding
    logo = models.ImageField(upload_to='settings/', blank=True, null=True)
    favicon = models.ImageField(upload_to='settings/', blank=True, null=True)
    
    # Theme Colors
    primary_color = models.CharField(max_length=7, default='#0066cc', help_text="Hex color code")
    secondary_color = models.CharField(max_length=7, default='#003d99', help_text="Hex color code")
    accent_color = models.CharField(max_length=7, default='#ff6600', help_text="Hex color code")
    
    # Typography
    font_family = models.CharField(max_length=100, default='Inter, sans-serif')
    
    # Contact & Social
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    whatsapp = models.CharField(max_length=20, blank=True)
    address_en = models.TextField(blank=True)
    address_ar = models.TextField(blank=True)
    
    # Social Media
    facebook_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    youtube_url = models.URLField(blank=True, null=True)
    
    # Footer
    footer_text_en = models.TextField(blank=True)
    footer_text_ar = models.TextField(blank=True)
    
    # Update tracking
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('Site Settings')
        verbose_name_plural = _('Site Settings')
    
    def __str__(self):
        return f"Site Settings - {self.site_name_en}"
    
    def save(self, *args, **kwargs):
        # Ensure only one settings record exists
        if not self.pk and SiteSettings.objects.exists():
            self.pk = SiteSettings.objects.first().pk
        super().save(*args, **kwargs)


class Page(models.Model):
    """
    Custom pages (About, Contact, etc.)
    """
    slug = models.SlugField(unique=True)
    title_en = models.CharField(max_length=255)
    title_ar = models.CharField(max_length=255)
    content_en = models.TextField()
    content_ar = models.TextField()
    
    meta_description_en = models.CharField(max_length=160, blank=True)
    meta_description_ar = models.CharField(max_length=160, blank=True)
    
    is_published = models.BooleanField(default=True)
    show_in_footer = models.BooleanField(default=False)
    
    created_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, related_name='created_pages')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['title_en']
        verbose_name = _('Page')
        verbose_name_plural = _('Pages')
    
    def __str__(self):
        return self.title_en


class Banner(models.Model):
    """
    Homepage and promotional banners
    """
    title_en = models.CharField(max_length=255)
    title_ar = models.CharField(max_length=255)
    description_en = models.TextField(blank=True)
    description_ar = models.TextField(blank=True)
    
    image = models.ImageField(upload_to='banners/')
    cta_text_en = models.CharField(max_length=100, blank=True)
    cta_text_ar = models.CharField(max_length=100, blank=True)
    cta_url = models.CharField(max_length=500, blank=True, help_text="URL or internal link")
    
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = _('Banner')
        verbose_name_plural = _('Banners')
    
    def __str__(self):
        return self.title_en


class FAQ(models.Model):
    """
    Frequently asked questions
    """
    question_en = models.CharField(max_length=500)
    question_ar = models.CharField(max_length=500)
    answer_en = models.TextField()
    answer_ar = models.TextField()
    
    category = models.CharField(max_length=100, blank=True, help_text="e.g., Admissions, Tuition, etc.")
    order = models.IntegerField(default=0)
    is_visible = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['category', 'order']
        verbose_name = _('FAQ')
        verbose_name_plural = _('FAQs')
    
    def __str__(self):
        return self.question_en[:50]


class Testimonial(models.Model):
    """
    Student/Alumni testimonials
    """
    author_name = models.CharField(max_length=255)
    author_title_en = models.CharField(max_length=255, blank=True)
    author_title_ar = models.CharField(max_length=255, blank=True)
    
    university = models.ForeignKey('university.University', on_delete=models.CASCADE, null=True, blank=True, related_name='testimonials')
    program = models.ForeignKey('university.Program', on_delete=models.CASCADE, null=True, blank=True, related_name='testimonials')
    
    content_en = models.TextField()
    content_ar = models.TextField()
    
    rating = models.IntegerField(default=5, help_text="1-5 stars")
    author_image = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    
    order = models.IntegerField(default=0)
    is_visible = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = _('Testimonial')
        verbose_name_plural = _('Testimonials')
    
    def __str__(self):
        return author_name


class SiteSection(models.Model):
    """
    Homepage sections (hero, featured, etc.)
    For page builder in Phase 2
    """
    SECTION_TYPES = [
        ('hero', 'Hero Section'),
        ('featured_unis', 'Featured Universities'),
        ('featured_programs', 'Featured Programs'),
        ('testimonials', 'Testimonials'),
        ('cta', 'Call to Action'),
        ('newsletter', 'Newsletter'),
        ('custom', 'Custom Content'),
    ]
    
    key = models.SlugField(unique=True)
    section_type = models.CharField(max_length=50, choices=SECTION_TYPES)
    title_en = models.CharField(max_length=255, blank=True)
    title_ar = models.CharField(max_length=255, blank=True)
    content_en = models.TextField(blank=True)
    content_ar = models.TextField(blank=True)
    
    image = models.ImageField(upload_to='sections/', blank=True, null=True)
    data = models.JSONField(default=dict, help_text="Additional data as JSON")
    
    order = models.IntegerField(default=0)
    is_visible = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = _('Site Section')
        verbose_name_plural = _('Site Sections')
    
    def __str__(self):
        return f"{self.key} - {self.get_section_type_display()}"
