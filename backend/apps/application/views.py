"""
Application views
Student application CRUD, document upload, status tracking
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Application, Document
from .serializers import ApplicationSerializer, DocumentSerializer


class ApplicationViewSet(viewsets.ModelViewSet):
    """
    Application CRUD for students
    - Students can create/view/edit their own applications
    - Admins can view/manage all applications
    """
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)
    
    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Application.objects.all()
        return Application.objects.filter(applicant=user)
    
    def create(self, request, *args, **kwargs):
        """Create new application"""
        data = request.data.copy()
        data['applicant'] = request.user.id
        serializer = self.get_serializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Application created',
            }, status=status.HTTP_201_CREATED)
        return Response({
            'success': False,
            'errors': serializer.errors,
            'message': 'Failed to create application',
        }, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'])
    def submit(self, request, pk=None):
        """Submit application for review"""
        application = self.get_object()
        if application.status != 'draft':
            return Response({
                'success': False,
                'message': 'Application already submitted',
            }, status=status.HTTP_400_BAD_REQUEST)
        
        application.status = 'submitted'
        application.save()
        return Response({
            'success': True,
            'data': ApplicationSerializer(application).data,
            'message': 'Application submitted',
        })
    
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        """Admin approve application"""
        if not request.user.is_staff:
            return Response({'success': False, 'message': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        application = self.get_object()
        application.status = 'accepted'
        application.reviewed_by = request.user
        application.save()
        return Response({'success': True, 'message': 'Application approved'})
    
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        """Admin reject application"""
        if not request.user.is_staff:
            return Response({'success': False, 'message': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        application = self.get_object()
        application.status = 'rejected'
        application.admin_notes = request.data.get('notes', '')
        application.reviewed_by = request.user
        application.save()
        return Response({'success': True, 'message': 'Application rejected'})


class DocumentViewSet(viewsets.ModelViewSet):
    """
    Document upload and management
    - Students upload files
    - Admins review and approve/reject
    """
    serializer_class = DocumentSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)
    
    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Document.objects.all()
        return Document.objects.filter(application__applicant=user)
    
    def create(self, request, *args, **kwargs):
        """Upload document"""
        # To be implemented with file validation
        return Response({'success': True, 'message': 'Document uploaded'}, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        """Admin approve document"""
        if not request.user.is_staff:
            return Response({'success': False}, status=status.HTTP_403_FORBIDDEN)
        
        document = self.get_object()
        document.status = 'approved'
        document.reviewed_by = request.user
        document.save()
        return Response({'success': True, 'message': 'Document approved'})
    
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        """Admin reject document"""
        if not request.user.is_staff:
            return Response({'success': False}, status=status.HTTP_403_FORBIDDEN)
        
        document = self.get_object()
        document.status = 'rejected'
        document.admin_comment_en = request.data.get('comment', '')
        document.reviewed_by = request.user
        document.save()
        return Response({'success': True, 'message': 'Document rejected'})
