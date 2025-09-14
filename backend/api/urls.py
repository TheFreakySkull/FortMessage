from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework import routers
from . import views

app_name = 'api'

router = routers.SimpleRouter(trailing_slash=False)
router.register(r'invites', views.InviteViewSet, basename='invites')
urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='get_token'),
    path('token/refresh', TokenRefreshView.as_view(), name='refresh_token'),
    path('register/', views.Register.as_view(), name='register'),
]

urlpatterns += router.urls 
