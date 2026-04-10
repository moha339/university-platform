"""
Auth app URLs
"""
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

app_name = 'auth'

urlpatterns = [
    # Authentication
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # User Profile
    path('user/profile/', views.UserProfileView.as_view(), name='user_profile'),
    path('user/update/', views.UpdateUserProfileView.as_view(), name='update_profile'),
    
    # Password
    path('password/change/', views.ChangePasswordView.as_view(), name='change_password'),
    path('password/reset/', views.ResetPasswordView.as_view(), name='reset_password'),
    path('password/reset/<str:token>/', views.ResetPasswordConfirmView.as_view(), name='reset_password_confirm'),
    
    # Verification
    path('verify-email/', views.VerifyEmailView.as_view(), name='verify_email'),
    path('resend-verification/', views.ResendVerificationView.as_view(), name='resend_verification'),
]
