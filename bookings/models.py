from django.db import models
from django.contrib.auth.models import User

class Booking(models.Model):
    patient_name = models.CharField(max_length=100, default='Anonymous')
    phone = models.CharField(max_length=20, default='+254700000000')
    lab = models.ForeignKey('labs.Lab', on_delete=models.CASCADE)
    test_type = models.CharField(max_length=100)
    appointment_date = models.DateField()

    def __str__(self):
        return f"{self.patient_name} - {self.test_type} @ {self.lab.name}"
