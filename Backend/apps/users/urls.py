from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UsuarioViewSet, ClienteViewSet, LoginView, LogoutView, ForgotPasswordView, ResetPasswordView, CheckEmailView, ChangePasswordView, BlockedAccountsView, UnblockAccountView

router = DefaultRouter()
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'',         UsuarioViewSet, basename='user')

urlpatterns = [
    path('login/',           LoginView.as_view(),          name='login'),
    path('logout/',          LogoutView.as_view(),         name='logout'),
    path('check-email/',     CheckEmailView.as_view(),     name='check-email'),
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot-password'),
    path('reset-password/',  ResetPasswordView.as_view(),  name='reset-password'),
    path('change-password/',    ChangePasswordView.as_view(),    name='change-password'),
    path('blocked-accounts/',   BlockedAccountsView.as_view(),   name='blocked-accounts'),
    path('unblock-account/',    UnblockAccountView.as_view(),    name='unblock-account'),
    path('', include(router.urls)),
]
