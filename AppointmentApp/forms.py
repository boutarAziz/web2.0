
from .models import Appointement 
from django import forms

class AppointementForm(forms.ModelForm):
    class Meta:
        model = Appointement
        fields = ['appointment_date' , 'reason']
        labels = {
        'appointment_date' : 'Date du rdv',
        'reason' : 'Raison/Motif',          
        }
        widgets = {
       'appointment_date' : forms.DateInput(
        attrs={'type': 'date'},
        format=('%Y-%m-%d')  
        ),
        'reason' : forms.Textarea(attrs={'rows':3})        
        }
        