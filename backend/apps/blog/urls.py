"""
Blog app URLs
"""
from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'blog'

router = DefaultRouter()
router.register(r'posts', views.BlogPostViewSet, basename='blogpost')

urlpatterns = router.urls
