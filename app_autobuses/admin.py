from django.contrib import admin
from .models import Autobus

@admin.register(Autobus)
class AutobusAdmin(admin.ModelAdmin):
    list_display = ('id_autobus', 'numero_economico', 'placa', 'marca', 'capacidad_pasajeros', 'tipo_servicio')
    list_filter = ('marca', 'tipo_servicio')
    search_fields = ('id_autobus', 'placa', 'numero_economico')