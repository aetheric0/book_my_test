from django.db import models
from django.contrib.auth.models import User

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lab = models.ForeignKey('labs.Lab', on_delete=models.CASCADE)
    test_type = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    confirmed = models.BooleanField(default=False)
