

from AppointmentApp.forms import AppointementForm
from AppointmentApp.models import Appointement
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.template import context
from AccountApp.models import Doctor, Patient
from django.http import HttpResponse, Http404
from django.shortcuts import render, get_object_or_404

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

class ListPatient(ListView):
    model = Patient
    template_name = 'account/liste_patient.html'
    context_object_name = 'patients'

class MesRdvs(ListView):
    #model = Appointement
    context_object_name = 'rendezvous'
    template_name = 'account/RendezVousbyPatient.html'
    def get_queryset(self):
        self.patient = get_object_or_404(Patient ,
         pk = self.kwargs['user_id'])
        return (Appointement.objects.filter(patient=self.patient)
        .select_related('doctor'))
    def get_context_data(self , **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context 

class UpdateRdvView(UpdateView):
    model = Appointement
    #fields = ['appointment_date', 'status']
    form_class = AppointementForm   
    template_name = 'account/rdv_patient_form.html'

    def get_success_url(self):
        return reverse_lazy('listeRendezVousbyPatient', args=[self.object.patient.pk])
    
class DeleteAppointement(DeleteView):
    model = Appointement
    template_name = 'account/rdv_patient_confirm_delete.html'
    def get_success_url(self):
        return reverse_lazy('listeRendezVousbyPatient', args=[self.object.patient.pk])
    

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

    
    

    