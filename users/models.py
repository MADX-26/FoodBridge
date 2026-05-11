from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):

    USER_TYPES = (
        ('restaurant', 'Restaurant'),
        ('customer', 'Customer'),
        ('ngo', 'NGO'),
    )

    user_type = models.CharField(
        max_length=100,
        choices=USER_TYPES
    )