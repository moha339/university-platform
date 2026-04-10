"""
Notifications views
Contact inquiries, notifications, audit logs
"""
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import ContactInquiry, Notification, AuditLog
from .serializers import ContactInquirySerializer, NotificationSerializer, AuditLogSerializer


class ContactInquiryViewSet(viewsets.ModelViewSet):
    """Contact form submissions"""
    serializer_class = ContactInquirySerializer
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Inquiry sent successfully',
            }, status=status.HTTP_201_CREATED)
        return Response({
            'success': False,
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)


class NotificationViewSet(viewsets.ReadOnlyModelViewSet):
    """User notifications"""
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Notification.objects.filter(recipient=self.request.user)


class AuditLogListView(APIView):
    """Audit logs (admin only)"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        if not request.user.is_staff:
            return Response({'success': False}, status=status.HTTP_403_FORBIDDEN)
        
        logs = AuditLog.objects.all()[:100]  # Last 100 actions
        serializer = AuditLogSerializer(logs, many=True)
        return Response({
            'success': True,
            'data': serializer.data,
        })
