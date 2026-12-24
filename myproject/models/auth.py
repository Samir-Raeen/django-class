from django.db import models
# from django.contrib.admin import models

class User(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)

    reset_otp_hash = models.CharField(max_length=128,blank=True, null=True)

    reset_otp_expires = models.DateTimeField(
        blank=True,
        null=True
    )

    reset_otp_attempts = models.PositiveIntegerField(default=0)

def __str__(self):
    return self.username
