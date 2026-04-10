"""
University views
Universities and programs listing, filtering, detail views
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import University, Program, ProgramRequiredDocument
from .serializers import UniversitySerializer, ProgramSerializer


class UniversityViewSet(viewsets.ModelViewSet):
    """
    University CRUD and listing
    List: GET /api/v1/universities/
    Create: POST /api/v1/universities/
    Retrieve: GET /api/v1/universities/{id}/
    Update: PUT/PATCH /api/v1/universities/{id}/
    Delete: DELETE /api/v1/universities/{id}/
    """
    queryset = University.objects.all()
    serializer_class = UniversitySerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['country', 'city', 'status']
    search_fields = ['name_en', 'name_ar', 'country', 'city']
    ordering_fields = ['name_en', 'created_at']
    
    def get_queryset(self):
        queryset = University.objects.all()
        # Filter by status for public API
        status_filter = self.request.query_params.get('status')
        if not self.request.user.is_staff:
            queryset = queryset.filter(status__in=['active', 'featured'])
        return queryset


class ProgramViewSet(viewsets.ModelViewSet):
    """Program CRUD and listing"""
    queryset = Program.objects.all()
    serializer_class = ProgramSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['university', 'degree_level', 'specialization_category', 'status']
    search_fields = ['name_en', 'name_ar', 'specialization_category']
    ordering_fields = ['name_en', 'created_at']
    
    def get_queryset(self):
        if not self.request.user.is_staff:
            return Program.objects.filter(status__in=['active', 'featured'])
        return Program.objects.all()


class ProgramRequiredDocumentViewSet(viewsets.ModelViewSet):
    """Required documents for programs"""
    queryset = ProgramRequiredDocument.objects.all()
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['get'])
    def by_program(self, request):
        program_id = request.query_params.get('program_id')
        if program_id:
            documents = ProgramRequiredDocument.objects.filter(program_id=program_id)
            serializer = self.get_serializer(documents, many=True)
            return Response({
                'success': True,
                'data': serializer.data,
            })
        return Response({
            'success': False,
            'message': 'program_id required',
        }, status=status.HTTP_400_BAD_REQUEST)
