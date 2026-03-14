from django.db import models
from django.core.validators import RegexValidator


phone_validator = RegexValidator(
    regex=r'^\d{10}$',
    message="Phone number must be exactly 10 digits."
)


class Patient(models.Model):

    full_name = models.CharField(max_length=200)

    gender = models.CharField(
        max_length=10,
        choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')]
    )

    date_of_birth = models.DateField()
    blood_group = models.CharField(max_length=5)

    phone_number = models.CharField(
    max_length=10,
    unique=True
    )

    emergency_contact = models.CharField(
        max_length=10,
        validators=[phone_validator]
    )

    assigned_ward = models.CharField(max_length=50)
    attending_doctor = models.CharField(max_length=100)

    medical_history = models.TextField(
        help_text="Previous surgeries, allergies, etc."
    )

    current_symptoms = models.TextField()

    admission_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.assigned_ward}"