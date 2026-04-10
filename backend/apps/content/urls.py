"""
Content app URLs
"""
from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'content'

router = DefaultRouter()
router.register(r'pages', views.PageViewSet, basename='page')
router.register(r'banners', views.BannerViewSet, basename='banner')
router.register(r'faqs', views.FAQViewSet, basename='faq')
router.register(r'testimonials', views.TestimonialViewSet, basename='testimonial')
router.register(r'sections', views.SiteSectionViewSet, basename='section')

urlpatterns = router.urls

urlpatterns += [
    path('settings/', views.SiteSettingsView.as_view(), name='settings'),
    path('settings/update/', views.UpdateSiteSettingsView.as_view(), name='update_settings'),
]
