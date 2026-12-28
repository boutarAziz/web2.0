
from AccountApp.views import PatientCreationView
from django.contrib.auth.views import LogoutView
from django.contrib.auth.views import LoginView
from AccountApp.views import *
from unicodedata import name
from django.urls import path
from django import dispatch

urlpatterns = [
    path('home/<str:name>' , home , name = 'homepage'),
    path('doctors/', ListDoctorView.as_view(), name = 'listedoctors'),
    path('doctors/<int:id>' , detailDoctor , name='detaildoctor'),
    path('doctors/create/' , AddDoctorView.as_view() , name='createdoctor') ,
    path('patient/', ListPatient.as_view(), name = 'listpatient'),
    path('patient/<int:user_id>/rendezvous/', MesRdvs.as_view(), name = 'listeRendezVousbyPatient' ),
    path('patient/<int:pk>/rendezvous/update/' , UpdateRdvView.as_view(), name = 'updateRDV'),
    path('patient/<int:pk>/rendezvous/delete/' , DeleteAppointement.as_view(), name = 'deleteRDV'),
    path('login/', LoginView.as_view(template_name='account/login.html'), name='login'),
    path('logout/',LogoutView.as_view(next_page='login'),name = 'logout' )  ,
    path('patients/register/',PatientCreationView.as_view(), name = 'patient_register' )   

]