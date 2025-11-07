# app_Granja_Vacas/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Vaca, Produccion
from django.urls import reverse

def inicio_Granja_Vacas(request):
    # muestra información del sistema + imagen
    return render(request, 'inicio.html', {})

def agregar_vaca(request):
    if request.method == 'POST':
        # sin validación (según tu instrucción)
        Vaca.objects.create(
            numero_identificacion = request.POST.get('numero_identificacion'),
            nombre = request.POST.get('nombre') or None,
            fecha_nacimiento = request.POST.get('fecha_nacimiento'),
            raza = request.POST.get('raza'),
            estado_reproductivo = request.POST.get('estado_reproductivo') or "No gestante",
            peso_kg = request.POST.get('peso_kg') or 0,
            corral_actual = request.POST.get('corral_actual'),
            notas = request.POST.get('notas',''),
        )
        return redirect('ver_vacas')
    return render(request, 'Vacas/agregar_vaca.html', {})

def ver_vacas(request):
    vacas = Vaca.objects.all().order_by('numero_identificacion')
    return render(request, 'Vacas/ver_vacas.html', {'vacas': vacas})

def actualizar_vaca(request, pk):
    vaca = get_object_or_404(Vaca, pk=pk)
    return render(request, 'Vacas/actualizar_vaca.html', {'vaca': vaca})

def realizar_actualizacion_vaca(request, pk):
    vaca = get_object_or_404(Vaca, pk=pk)
    if request.method == 'POST':
        vaca.numero_identificacion = request.POST.get('numero_identificacion')
        vaca.nombre = request.POST.get('nombre') or None
        vaca.fecha_nacimiento = request.POST.get('fecha_nacimiento')
        vaca.raza = request.POST.get('raza')
        vaca.estado_reproductivo = request.POST.get('estado_reproductivo') or "No gestante"
        vaca.peso_kg = request.POST.get('peso_kg') or 0
        vaca.corral_actual = request.POST.get('corral_actual')
        vaca.notas = request.POST.get('notas','')
        vaca.save()
        return redirect('ver_vacas')
    return redirect('ver_vacas')

def borrar_vaca(request, pk):
    vaca = get_object_or_404(Vaca, pk=pk)
    if request.method == 'POST':
        vaca.delete()
        return redirect('ver_vacas')
    return render(request, 'Vacas/borrar_vaca.html', {'vaca': vaca})

def ver_produccion(request):
    producciones = Produccion.objects.all()
    return render(request, 'produccion/ver_produccion.html', {'producciones': producciones})

def agregar_produccion(request):
    vacas = Vaca.objects.all()
    if request.method == 'POST':
        vaca_id = request.POST.get('vaca')
        Produccion.objects.create(
            vaca_id=vaca_id,
            fecha_registro=request.POST.get('fecha_registro'),
            cantidad_litros=request.POST.get('cantidad_litros'),
            turno=request.POST.get('turno'),
            calidad=request.POST.get('calidad'),
            empleado_registro=request.POST.get('empleado_registro'),
            equipo_usado=request.POST.get('equipo_usado')
        )
        return redirect('ver_produccion')
    return render(request, 'produccion/agregar_produccion.html', {'vacas': vacas})

def actualizar_produccion(request, pk):
    produccion = get_object_or_404(Produccion, pk=pk)
    vacas = Vaca.objects.all()
    return render(request, 'produccion/actualizar_produccion.html', {'produccion': produccion, 'vacas': vacas})

def realizar_actualizacion_produccion(request, pk):
    produccion = get_object_or_404(Produccion, pk=pk)
    if request.method == 'POST':
        produccion.vaca_id = request.POST.get('vaca')
        produccion.fecha_registro = request.POST.get('fecha_registro')
        produccion.cantidad_litros = request.POST.get('cantidad_litros')
        produccion.turno = request.POST.get('turno')
        produccion.calidad = request.POST.get('calidad')
        produccion.empleado_registro = request.POST.get('empleado_registro')
        produccion.equipo_usado = request.POST.get('equipo_usado')
        produccion.save()
        return redirect('ver_produccion')
    return redirect('ver_produccion')

def borrar_produccion(request, pk):
    produccion = get_object_or_404(Produccion, pk=pk)
    if request.method == 'POST':
        produccion.delete()
        return redirect('ver_produccion')
    return render(request, 'produccion/borrar_produccion.html', {'produccion': produccion})