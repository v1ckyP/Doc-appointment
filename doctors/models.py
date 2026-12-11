from django.db import models
from django.contrib.auth.models import User


class Specialization(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Doctor(models.Model):
    # Existing doctor records remain valid; an admin can link a login later.
    user = models.OneToOneField(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="doctor_profile"
    )
    name = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    experience = models.PositiveIntegerField()
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2)
    specialization = models.ForeignKey(
        Specialization, on_delete=models.CASCADE, related_name='doctors'
    )
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    available = models.BooleanField(default=True)
    image = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.name
