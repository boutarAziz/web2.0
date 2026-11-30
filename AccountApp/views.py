from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from django.template import context
from AccountApp.models import Doctor
from django.http import HttpResponse, Http404
from django.shortcuts import render

# Create your views here.

def home(req,name):
    return HttpResponse(f"Hello {name}")

"""def listDoctor(request):
    liste = Doctor.objects.all()
    return render(request , 'account/liste.html' ,
        {
            'doctors' : liste
            }
    )"""

class ListDoctorView(ListView):
    model = Doctor
    template_name = "account/liste.html"
    context_object_name = 'doctors'

class AddDoctorView(CreateView):
    model = Doctor
    template_name = "account/form.html"
    fields = '__all__'
    success_url = reverse_lazy('listedoctors')

def detailDoctor(req,id):
    try:
        doctor = Doctor.objects.get(pk=id)
        liste_app = doctor.appointments.all()
    except Doctor.DoesNotExist:
        raise Http404("Docteur n'a pas trouvé")
    return render(req,'account/detailDoctor.html',{
        'doctor':doctor,
        'appointments':liste_app
    })
    

    