from django.db import models


class Pais(models.Model):
    id = models.AutoField(primary_key=True)
    codigo = models.CharField(max_length=45, unique=True)
    descripcion = models.CharField(max_length=25)
    isActive = models.BooleanField(default=True)

    class Meta:
        db_table = 'pais'
        verbose_name = 'País'
        verbose_name_plural = 'Países'

    def __str__(self):
        return self.descripcion


class Ciudad(models.Model):
    id = models.AutoField(primary_key=True)
    idPais = models.ForeignKey(Pais, on_delete=models.CASCADE, db_column='idPais')
    codigo = models.CharField(max_length=10)
    descripcion = models.CharField(max_length=150)
    isActive = models.BooleanField(default=True)

    class Meta:
        db_table = 'ciudad'
        verbose_name = 'Ciudad'
        verbose_name_plural = 'Ciudades'

    def __str__(self):
        return self.descripcion
