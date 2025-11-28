from django import forms
from .models import PQRS

class PQRSForm(forms.ModelForm):
    class Meta:
        model = PQRS
        fields = ['tipo', 'asunto', 'descripcion']
        widgets = {
            'tipo': forms.Select(attrs={'class': 'form-select custom-input', 'style': 'height: 50px;'}),
            'asunto': forms.TextInput(attrs={'class': 'form-control custom-input', 'placeholder': 'Ej: Mantenimiento de luminarias', 'style': 'height: 50px;'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control custom-input', 'rows': 4, 'placeholder': 'Describa aquí los detalles detallados de su solicitud...'}),
        }
