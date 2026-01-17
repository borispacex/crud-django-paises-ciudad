from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Pais, Ciudad
from .serializers import PaisSerializer, CiudadSerializer


# ========== VISTAS HTML (Original) ==========

# PAIS Views
class PaisListView(ListView):
    model = Pais
    template_name = 'crud/pais_list.html'
    context_object_name = 'paises'


class PaisCreateView(CreateView):
    model = Pais
    template_name = 'crud/pais_form.html'
    fields = ['codigo', 'descripcion', 'isActive']
    success_url = reverse_lazy('pais_list')


class PaisUpdateView(UpdateView):
    model = Pais
    template_name = 'crud/pais_form.html'
    fields = ['codigo', 'descripcion', 'isActive']
    success_url = reverse_lazy('pais_list')


class PaisDeleteView(DeleteView):
    model = Pais
    template_name = 'crud/pais_confirm_delete.html'
    success_url = reverse_lazy('pais_list')


# CIUDAD Views
class CiudadListView(ListView):
    model = Ciudad
    template_name = 'crud/ciudad_list.html'
    context_object_name = 'ciudades'


class CiudadCreateView(CreateView):
    model = Ciudad
    template_name = 'crud/ciudad_form.html'
    fields = ['idPais', 'codigo', 'descripcion', 'isActive']
    success_url = reverse_lazy('ciudad_list')


class CiudadUpdateView(UpdateView):
    model = Ciudad
    template_name = 'crud/ciudad_form.html'
    fields = ['idPais', 'codigo', 'descripcion', 'isActive']
    success_url = reverse_lazy('ciudad_list')


class CiudadDeleteView(DeleteView):
    model = Ciudad
    template_name = 'crud/ciudad_confirm_delete.html'
    success_url = reverse_lazy('ciudad_list')


# ========== API REST (Nuevo) ==========

class PaisViewSet(viewsets.ModelViewSet):
    queryset = Pais.objects.all()
    serializer_class = PaisSerializer


class CiudadViewSet(viewsets.ModelViewSet):
    queryset = Ciudad.objects.all()
    serializer_class = CiudadSerializer
