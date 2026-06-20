from django.db import models
from django.contrib.auth.models import AbstractUser 

class User(AbstractUser):
    ROLE_CHOICES = (
        ('ADMIN', 'Adminstrateur'),
        ('ACCOUNTANT', 'Comptable'),
        ('SUPERVISOR', 'Superviseur'),
        ('TEACHER', 'Enseignant'),
        ('PARENT', 'Parent'),
    )
    role = models.CharField(
        max_length=20 , choices=ROLE_CHOICES, default='PARENT'
    )
    
    phone = models.CharField(
        max_length=15 , 
    )
    
    email = models.EmailField(
        unique=True,
        blank=True,
        null=True
    )
    adresse = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )
    
    force_password_change = models.BooleanField(
        default=True
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    updated_at = models.DateTimeField(auto_now=True)