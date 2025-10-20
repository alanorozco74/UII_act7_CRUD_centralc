from django.db import models

class Autobus(models.Model):
    TIPO_SERVICIO = [
        ('Ejecutivo', 'Ejecutivo'),
        ('Económico', 'Económico'),
        ('Primera Clase', 'Primera Clase'),
        ('Lujo', 'Lujo'),
    ]
    
    id_autobus = models.CharField(max_length=10, unique=True, verbose_name="ID Autobús")
    numero_economico = models.CharField(max_length=20, verbose_name="Número Económico")
    placa = models.CharField(max_length=10, verbose_name="Placa")
    marca = models.CharField(max_length=50, verbose_name="Marca")
    capacidad_pasajeros = models.IntegerField(verbose_name="Capacidad de Pasajeros")
    tipo_servicio = models.CharField(max_length=20, choices=TIPO_SERVICIO, verbose_name="Tipo de Servicio")
    
    class Meta:
        verbose_name = "Autobús"
        verbose_name_plural = "Autobuses"
    
    def __str__(self):
        return f"{self.id_autobus} - {self.marca} ({self.placa})"