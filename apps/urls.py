from django.urls import path
from .views import (
    RegisterView, LoginView, LogoutView, UserProfileView, UserDetailView,
    SendEmailCodeView, EmailRegisterView, CaptchaView
)

app_name = 'apps'

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', UserProfileView.as_view(), name='profile'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user-detail'),
    path('send-email-code/', SendEmailCodeView.as_view(), name='send-email-code'),
    path('email-register/', EmailRegisterView.as_view(), name='email-register'),
    path('captcha/', CaptchaView.as_view(), name='captcha'),
]
