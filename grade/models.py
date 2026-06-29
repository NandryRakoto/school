from django.db import models
from academics.models import Subject , SchoolClass
class Assessement(models.Model):
    TYPE_CHOICES = (
        ("HOMEWORK", "Devoir"),
        ("TEST", "Contrôle"),
        ("EXAM", "Examen"),
    )
    
    title = models.CharField(
        max_length=100
    )
    
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )
    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.CASCADE
    )
    
    type = models.CharField(
        max_length=50,
        choices=TYPE_CHOICES,
    )
    max_scrore = models.PositiveIntegerField()
    date = models.DateField()
    
class Grade(models.Model):
    student = models.ForeignKey(
        'students.Student',
        on_delete=models.CASCADE
    )
    assessment = models.ForeignKey(
        Assessement,
        on_delete=models.CASCADE
    )
    score = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )