
from AccountApp.views import *
from unicodedata import name
from django.urls import path
from django import dispatch

urlpatterns = [
    path('home/<str:name>' , home , name = 'homepage'),
    path('doctors/', ListDoctorView.as_view(), name = 'listedoctors'),
    path('doctors/<int:id>' , detailDoctor , name='detaildoctor'),
    path('doctors/create/' , AddDoctorView.as_view() , name='createdoctor')   
]