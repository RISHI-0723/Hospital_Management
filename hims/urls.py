from django.urls import path
from django.shortcuts import redirect
from . import views

urlpatterns = [

    path('', lambda request: redirect('patient_start')),

    path(
        'patient/add/',
        views.patient_wizard,
        {'step': 1},
        name='patient_start'
    ),

    path(
        'patient/add/step/<int:step>/',
        views.patient_wizard,
        name='patient_wizard'
    ),

]