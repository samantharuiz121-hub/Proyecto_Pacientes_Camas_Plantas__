from django.shortcuts import render, get_object_or_404, redirect
from Academica.models import Paciente, Cama, Planta
from Academica.forms import PacienteForm, PlantaForm, CamaForm


# Pacientes

def listaPacientes(request):
    pacientes = Paciente.objects.all()
    return render(request, 'pacientes/listado_pacientes.html',
                 {'pacientes': pacientes})


def detallePaciente(request, id):
    paciente = get_object_or_404(Paciente, cedula_pac=id)
    return render(request, 'pacientes/detalle_paciente.html',
                 {'paciente': paciente})


# Plantas

def listaPlantas(request):
    plantas = Planta.objects.all()
    return render(request, 'plantas/listado_plantas.html',
                  {'plantas': plantas})


def detallePlanta(request, id):
    planta = get_object_or_404(Planta, numero_pln=id)
    return render(request, 'plantas/detalle_planta.html',
                  {'planta': planta})


# Camas

def listaCamas(request):
    camas = Cama.objects.select_related('numero_planta', 'cedula_paciente')
    return render(request, 'camas/listado_camas.html',
                  {'camas': camas})


def detalleCama(request, id):
    cama = get_object_or_404(Cama.objects.select_related('numero_planta', 'cedula_paciente'), codigo_cam=id)
    return render(request, 'camas/detalle_cama.html',
                  {'cama': cama})


# Registrar Pacientes

def registrarPaciente(request):
    if request.method == 'POST':
        formulario = PacienteForm(request.POST, request.FILES)

        if formulario.is_valid():
            formulario.save()
            return redirect('listado_pacientes')
    else:
        formulario = PacienteForm()

    return render(request, 'pacientes/formulario_paciente.html',
                  {'formulario': formulario})


# Registrar Plantas

def registrarPlanta(request):
    if request.method == 'POST':
        formulario = PlantaForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('listado_plantas')
    else:
        formulario = PlantaForm()

    return render(request, 'plantas/formulario_planta.html',
                  {'formulario': formulario})


# Registrar Camas

def registrarCama(request):
    if request.method == 'POST':
        formulario = CamaForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('listado_camas')
    else:
        formulario = CamaForm()

    return render(request, 'camas/formulario_cama.html',
                  {'formulario': formulario})
