from django import forms
from .models import Patient


BLOOD_GROUP_CHOICES = [
    ('A+', 'A+'),
    ('A-', 'A-'),
    ('B+', 'B+'),
    ('B-', 'B-'),
    ('AB+', 'AB+'),
    ('AB-', 'AB-'),
    ('O+', 'O+'),
    ('O-', 'O-'),
]


class BasicDetailsForm(forms.ModelForm):

    blood_group = forms.ChoiceField(
        choices=BLOOD_GROUP_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Patient
        fields = ['full_name', 'gender', 'date_of_birth', 'blood_group']

        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter patient full name'
            }),

            'gender': forms.Select(attrs={
                'class': 'form-control'
            }),

            'date_of_birth': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
        }


class ContactHospitalForm(forms.ModelForm):

    class Meta:
        model = Patient
        fields = [
            'phone_number',
            'emergency_contact',
            'assigned_ward',
            'attending_doctor'
        ]

        widgets = {
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter 10 digit phone number',
                'pattern': '[0-9]{10}',
                'maxlength': '10'
            }),

            'emergency_contact': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Emergency contact number',
                'pattern': '[0-9]{10}',
                'maxlength': '10'
}),

            'assigned_ward': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ward name or number'
            }),

            'attending_doctor': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Doctor name'
            }),
        }


class PatientHistoryForm(forms.ModelForm):

    class Meta:
        model = Patient
        fields = ['medical_history', 'current_symptoms']

        widgets = {

            'medical_history': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Previous surgeries, allergies, conditions...'
            }),

            'current_symptoms': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Current symptoms'
            }),
        }