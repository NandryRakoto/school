from django.db import models
from students.models import Student
from academics.models import Subject
from account.models import User

class Attendance(models.Model):
    
    STATUS_CHOICES = (
        ("PRESENT", "Présent"),
        ("ABSENT", "Absent"),
        ("LATE", "Retard"),
    )
    
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
    )
    date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PRESENT"
    )
    recorded_by = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
    )
    
class DisciplinaryAction(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
    )
    date = models.DateField()
    description = models.TextField()
    action_taken = models.TextField()
    recorded_by = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
    )