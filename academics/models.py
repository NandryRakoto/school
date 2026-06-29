from django.db import models
from account.models import User

class AcademicYear(models.Model):
    name = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=False)
    
    def save(self , *args , **kwargs):
        if self.is_active:
            AcademicYear.objects.filter(
                is_active=True
            ).exclude(
                pk=self.pk
            ).update(
                is_active=False
            )
        super().save(*args , **kwargs)
    
    def __str__(self):
        return self.name
    
class SchoolClass(models.Model):
    name = models.CharField(
        max_length=50,
    )
    level = models.CharField(
            max_length=20,
    )
    academin_year = models.ForeignKey(
        AcademicYear, 
        on_delete=models.CASCADE,
        related_name='classes'
    )
        
    def __str__(self):
        return f"{self.name} - {self.level}"

class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    coefficient = models.PositiveIntegerField(default=1)
    
    def __str__(self):
        return self.name
    
class Teacher(models.Model):
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='teacher_profile')
    photo = models.ImageField(upload_to='teacher_photos/', blank=True, null=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    hire_date = models.DateField()
    cv = models.FileField(upload_to='teacher_cvs/', blank=True, null=True)
    
    def __str__(self):
        return self.user.get_full_name()

class TeachingAssignment(models.Model):

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.CASCADE
    )

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.CASCADE
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "teacher",
                    "subject",
                    "school_class",
                    "academic_year",
                ],
                name="unique_teacher_assignment"
            )
        ]