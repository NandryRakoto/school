from django.db import models
from account.models import User
from academics.models import SchoolClass , AcademicYear

class Parent(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='parent_profile'
    )
    
    def __str__(self):
        return self.user.get_full_name()

class Student(models.Model):
    
    STATUS_CHOICES = (
        ("PRE_REGISTERED", "Pré-inscrit"),
        ("ACTIVE", "Actif"),
        ("SUSPENDED", "Suspendu"),
        ("GRADUATED", "Diplômé"),
    )
    
    first_name = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    last_name = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    birth_date = models.DateField()
    parent = models.ForeignKey(
        Parent,
        on_delete=models.PROTECT,
        related_name='children'
    )
    registration_number = models.CharField(
        max_length=30,
        unique=True,
        null=True,
        blank=True
    )
    
    photo = models.ImageField(
        upload_to='student_photos/', 
        blank=True, 
        null=True
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PRE_REGISTERED"
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    def __str__(self):
        return self.first_name

class Enrollment(models.Model):

    STATUS_CHOICES = (
        ("PRE_REGISTERED", "Pré-inscrit"),
        ("ACTIVE", "Actif"),
        ("SUSPENDED", "Suspendu"),
        ("GRADUATED", "Diplômé"),
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.PROTECT
    )

    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.PROTECT
    )

    enrollment_date = models.DateField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PRE_REGISTERED"
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:

        ordering = [
            "-academic_year"
        ]

        constraints = [

            models.UniqueConstraint(
                fields=[
                    "student",
                    "academic_year"
                ],
                name="unique_student_academic_year"
            )

        ]

    def __str__(self):
        return f"{self.student} - {self.school_class} - {self.academic_year}"