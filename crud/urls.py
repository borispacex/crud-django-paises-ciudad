from django.urls import path
from .views import (
    PaisListView, PaisCreateView, PaisUpdateView, PaisDeleteView,
    CiudadListView, CiudadCreateView, CiudadUpdateView, CiudadDeleteView
)

urlpatterns = [
    # PAIS URLs
    path('pais/', PaisListView.as_view(), name='pais_list'),
    path('pais/create/', PaisCreateView.as_view(), name='pais_create'),
    path('pais/<int:pk>/edit/', PaisUpdateView.as_view(), name='pais_edit'),
    path('pais/<int:pk>/delete/', PaisDeleteView.as_view(), name='pais_delete'),

    # CIUDAD URLs
    path('ciudad/', CiudadListView.as_view(), name='ciudad_list'),
    path('ciudad/create/', CiudadCreateView.as_view(), name='ciudad_create'),
    path('ciudad/<int:pk>/edit/', CiudadUpdateView.as_view(), name='ciudad_edit'),
    path('ciudad/<int:pk>/delete/', CiudadDeleteView.as_view(), name='ciudad_delete'),
]
