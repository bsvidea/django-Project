from django import forms
from .models import Pressure

class PressureForm(forms.ModelForm):
    class Meta:
        model = Pressure
        fields = '__all__'
        widgets = {
            'modelname': forms.TextInput(attrs={'class': 'form-control'}),
            'inputresistancefrom': forms.NumberInput(attrs={'class': 'form-control'}),
            'inputresistanceto': forms.NumberInput(attrs={'class': 'form-control'}),
            'outputresistancefrom': forms.NumberInput(attrs={'class': 'form-control'}),
            'outputresistanceto': forms.NumberInput(attrs={'class': 'form-control'}),
            'zeroabsolutefrom': forms.NumberInput(attrs={'class': 'form-control'}),
            'zeroabsoluteto': forms.NumberInput(attrs={'class': 'form-control'}),
            'fsofrom': forms.NumberInput(attrs={'class': 'form-control'}),
            'fsoto': forms.NumberInput(attrs={'class': 'form-control'}),
            'insulation': forms.NumberInput(attrs={'class': 'form-control'}),
            'nonlinearity': forms.NumberInput(attrs={'class': 'form-control'}),
        }
