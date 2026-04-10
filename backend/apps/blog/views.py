"""
Blog views
Blog post listing, filtering, search
"""
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import BlogPost
from .serializers import BlogPostSerializer


class BlogPostViewSet(viewsets.ModelViewSet):
    """Blog post CRUD and listing"""
    serializer_class = BlogPostSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'status']
    search_fields = ['title_en', 'title_ar', 'excerpt_en', 'excerpt_ar']
    ordering_fields = ['published_at', 'created_at']
    lookup_field = 'slug_en'
    
    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return BlogPost.objects.all()
        return BlogPost.objects.filter(status='published')
