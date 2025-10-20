from django.shortcuts import render, redirect, get_object_or_404
from .models import Autobus

def listar_autobuses(request):
    autobuses = Autobus.objects.all()
    return render(request, 'listar_autobuses.html', {'autobuses': autobuses})

def agregar_autobus(request):
    if request.method == 'POST':
        Autobus.objects.create(
            id_autobus=request.POST['id_autobus'],
            numero_economico=request.POST['numero_economico'],
            placa=request.POST['placa'],
            marca=request.POST['marca'],
            capacidad_pasajeros=request.POST['capacidad_pasajeros'],
            tipo_servicio=request.POST['tipo_servicio']
        )
        return redirect('listar_autobuses')
    return render(request, 'agregar_autobus.html')

def editar_autobus(request, id):
    autobus = get_object_or_404(Autobus, id=id)
    if request.method == 'POST':
        autobus.id_autobus = request.POST['id_autobus']
        autobus.numero_economico = request.POST['numero_economico']
        autobus.placa = request.POST['placa']
        autobus.marca = request.POST['marca']
        autobus.capacidad_pasajeros = request.POST['capacidad_pasajeros']
        autobus.tipo_servicio = request.POST['tipo_servicio']
        autobus.save()
        return redirect('listar_autobuses')
    return render(request, 'editar_autobus.html', {'autobus': autobus})

def borrar_autobus(request, id):
    autobus = get_object_or_404(Autobus, id=id)
    if request.method == 'POST':
        autobus.delete()
        return redirect('listar_autobuses')
    return render(request, 'borrar_autobus.html', {'autobus': autobus})
from django.shortcuts import render
from .models import Autobus

def listar_autobuses(request):
    autobuses = Autobus.objects.all()
    return render(request, 'listar_autobuses.html', {'autobuses': autobuses})