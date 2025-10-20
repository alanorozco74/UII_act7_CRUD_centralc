from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_autobuses, name='listar_autobuses'),
    path('agregar/', views.agregar_autobus, name='agregar_autobus'),
    path('editar/<int:id>/', views.editar_autobus, name='editar_autobus'),
    path('borrar/<int:id>/', views.borrar_autobus, name='borrar_autobus'),
]