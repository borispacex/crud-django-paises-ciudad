"""
URL configuration for config project.
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from crud.views import PaisViewSet, CiudadViewSet
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

# Router para API REST
router = DefaultRouter()
router.register(r'api/paises', PaisViewSet, basename='api-pais')
router.register(r'api/ciudades', CiudadViewSet, basename='api-ciudad')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('crud.urls')),
    path('', include(router.urls)),
    # Swagger/OpenAPI endpoints
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
