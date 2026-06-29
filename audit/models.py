from django.db import models
from account.models import User

class AuditLog(models.Model):
    
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null = True
    )
    action = models.CharField(
        max_length=100
    )
    model_name = models.CharField(
        max_length=100
    )
    object_id = models.CharField(
        max_length=100
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )