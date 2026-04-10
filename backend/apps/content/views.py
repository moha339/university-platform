"""
Content views
Pages, banners, FAQs, testimonials, site settings
"""
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import Page, Banner, FAQ, Testimonial, SiteSettings, SiteSection
from .serializers import PageSerializer, BannerSerializer, FAQSerializer, TestimonialSerializer, SiteSettingsSerializer


class PageViewSet(viewsets.ModelViewSet):
    """Page CRUD"""
    queryset = Page.objects.filter(is_published=True)
    serializer_class = PageSerializer
    permission_classes = [AllowAny]
    lookup_field = 'slug'


class BannerViewSet(viewsets.ReadOnlyModelViewSet):
    """Banner listing"""
    queryset = Banner.objects.filter(is_active=True).order_by('order')
    serializer_class = BannerSerializer
    permission_classes = [AllowAny]


class FAQViewSet(viewsets.ReadOnlyModelViewSet):
    """FAQ listing with category filtering"""
    queryset = FAQ.objects.filter(is_visible=True)
    serializer_class = FAQSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        category = self.request.query_params.get('category')
        if category:
            return FAQ.objects.filter(is_visible=True, category=category)
        return FAQ.objects.filter(is_visible=True)


class TestimonialViewSet(viewsets.ReadOnlyModelViewSet):
    """Testimonial listing"""
    queryset = Testimonial.objects.filter(is_visible=True)
    serializer_class = TestimonialSerializer
    permission_classes = [AllowAny]


class SiteSettingsView(APIView):
    """Get site settings and branding"""
    permission_classes = [AllowAny]
    
    def get(self, request):
        settings = SiteSettings.objects.first()
        if not settings:
            return Response({
                'success': False,
                'message': 'Settings not configured',
            }, status=status.HTTP_404_NOT_FOUND)
        
        serializer = SiteSettingsSerializer(settings)
        return Response({
            'success': True,
            'data': serializer.data,
        })


class UpdateSiteSettingsView(APIView):
    """Update site settings (admin only)"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        if not request.user.is_staff:
            return Response({'success': False}, status=status.HTTP_403_FORBIDDEN)
        
        settings = SiteSettings.objects.first()
        if not settings:
            settings = SiteSettings.objects.create()
        
        serializer = SiteSettingsSerializer(settings, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Settings updated',
            })
        return Response({
            'success': False,
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)


class SiteSectionViewSet(viewsets.ModelViewSet):
    """Homepage sections management"""
    queryset = SiteSection.objects.filter(is_visible=True)
    permission_classes = [AllowAny]
    filter_backends = ['section_type']
