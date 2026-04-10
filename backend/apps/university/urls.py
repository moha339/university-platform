"""
University app URLs
"""
from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'university'

router = DefaultRouter()
router.register(r'universities', views.UniversityViewSet, basename='university')
router.register(r'programs', views.ProgramViewSet, basename='program')
router.register(r'documents', views.ProgramRequiredDocumentViewSet, basename='document')

urlpatterns = router.urls
