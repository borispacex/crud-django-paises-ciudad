from rest_framework import serializers
from .models import Pais, Ciudad


class PaisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pais
        fields = ['id', 'codigo', 'descripcion', 'isActive']


class CiudadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ciudad
        fields = ['id', 'idPais', 'codigo', 'descripcion', 'isActive']
