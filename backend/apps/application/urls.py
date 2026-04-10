"""
Application app URLs
"""
from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'application'

router = DefaultRouter()
router.register(r'', views.ApplicationViewSet, basename='application')
router.register(r'documents', views.DocumentViewSet, basename='document')

urlpatterns = router.urls
