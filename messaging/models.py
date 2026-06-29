from django.db import models
from account.models import User

class Message(models.Model):
    
    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="sent_message",
    )
    receveir = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="received_messages"
    )
    subject = models.CharField(
        max_length=255
    )
    content = models.TextField()
    is_read = models.BooleanField(
        default=False
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )