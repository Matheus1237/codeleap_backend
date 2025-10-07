from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet

# Configuração do router para ViewSets
router = DefaultRouter()
router.register(r'careers', PostViewSet, basename='posts')

urlpatterns = [
    path('', include(router.urls)),
]
