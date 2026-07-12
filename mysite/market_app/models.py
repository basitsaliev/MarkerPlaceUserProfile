from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import datetime


class UserProfile(AbstractUser):
    age = models.IntegerField(validators=[MinValueValidator(18), MaxValueValidator(60)], null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    STATUS_CHOICES = (
        ('client', 'client'),
        ('owner', 'owner'),)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='client')
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.username}, {self.status}'
