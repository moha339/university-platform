"""
Auth views
User registration, login, profile management
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import User, UserProfile
from .serializers import RegisterSerializer, LoginSerializer, UserSerializer


class RegisterView(APIView):
    """User registration"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Registration successful. Please verify your email.',
            }, status=status.HTTP_201_CREATED)
        return Response({
            'success': False,
            'errors': serializer.errors,
            'message': 'Registration failed',
        }, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    """User login with JWT token"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data
            # Return tokens (to be implemented with SimpleJWT)
            return Response({
                'success': True,
                'data': {'user': UserSerializer(user).data},
                'message': 'Login successful',
            }, status=status.HTTP_200_OK)
        return Response({
            'success': False,
            'errors': serializer.errors,
            'message': 'Login failed',
        }, status=status.HTTP_401_UNAUTHORIZED)


class LogoutView(APIView):
    """User logout"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        # Token blacklisting to be implemented
        return Response({
            'success': True,
            'message': 'Logout successful',
        }, status=status.HTTP_200_OK)


class UserProfileView(APIView):
    """Get user profile"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        user = request.user
        serializer = UserSerializer(user)
        return Response({
            'success': True,
            'data': serializer.data,
        }, status=status.HTTP_200_OK)


class UpdateUserProfileView(APIView):
    """Update user profile"""
    permission_classes = [IsAuthenticated]
    
    def put(self, request):
        user = request.user
        serializer = UserSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Profile updated successfully',
            }, status=status.HTTP_200_OK)
        return Response({
            'success': False,
            'errors': serializer.errors,
            'message': 'Update failed',
        }, status=status.HTTP_400_BAD_REQUEST)


class ChangePasswordView(APIView):
    """Change user password"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        # To be implemented
        return Response({'success': True, 'message': 'Password changed'})


class ResetPasswordView(APIView):
    """Request password reset"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        # To be implemented
        return Response({'success': True, 'message': 'Password reset link sent'})


class ResetPasswordConfirmView(APIView):
    """Confirm password reset"""
    permission_classes = [AllowAny]
    
    def post(self, request, token):
        # To be implemented
        return Response({'success': True, 'message': 'Password reset'})


class VerifyEmailView(APIView):
    """Verify email address"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        # To be implemented
        return Response({'success': True, 'message': 'Email verified'})


class ResendVerificationView(APIView):
    """Resend verification email"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        # To be implemented
        return Response({'success': True, 'message': 'Verification email sent'})
