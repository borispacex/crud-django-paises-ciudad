from django.contrib import admin
from .models import Pais, Ciudad


@admin.register(Pais)
class PaisAdmin(admin.ModelAdmin):
    list_display = ('id', 'codigo', 'descripcion', 'isActive')
    list_filter = ('isActive',)
    search_fields = ('codigo', 'descripcion')


@admin.register(Ciudad)
class CiudadAdmin(admin.ModelAdmin):
    list_display = ('id', 'idPais', 'codigo', 'descripcion', 'isActive')
    list_filter = ('isActive', 'idPais')
    search_fields = ('codigo', 'descripcion')
