
from AccountApp.views import home
from unicodedata import name
from django.urls import path
from django import dispatch
urlpatterns = [
    path('home/' , home , name = 'homepage')
]