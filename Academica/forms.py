from django import forms
from Academica.models import Paciente, Planta, Cama


class PacienteForm(forms.ModelForm):

    class Meta:
        model = Paciente
        fields = [
            'cedula_pac',
            'nombre_pac',
            'apellidos_pac',
            'fecha_nac_pac',
            'foto_pac'
        ]


class PlantaForm(forms.ModelForm):

    class Meta:
        model = Planta
        fields = [
            'numero_pln',
            'nombre_pln'
        ]


class CamaForm(forms.ModelForm):

    class Meta:
        model = Cama
        fields = [
            'codigo_cam',
            'detalle_cam',
            'fecha',
            'numero_planta',
            'cedula_paciente'
        ]
