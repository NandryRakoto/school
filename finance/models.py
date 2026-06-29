from django.db import models
from students.models import Student
from account.models import User
from academics.models import Teacher 
class Fee(models.Model):
    
    name = models.CharField(
        max_length=100
    )
    
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    due_date = models.DateField()
    
    school_class = models.ForeignKey(
        'academics.SchoolClass',
        on_delete=models.CASCADE,
        related_name='fees'
    )
    
class Payment(models.Model):
     student = models.ForeignKey(
         Student,
         on_delete=models.CASCADE
     )
     
     fee = models.ForeignKey(
         Fee,
         on_delete=models.CASCADE
     )
     amound_paid = models.DecimalField(
         max_digits=12,
         decimal_places=2
     )
     payement_date = models.DateField()
     
     recorded_by = models.ForeignKey(
         User,
         on_delete=models.PROTECT
     )
     receipt_number = models.CharField(
         max_length=100,
         unique = True
     )
     
class SalaryPayement(models.Model) : 
    
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE
    )
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )
    month = models.DateField()
    payement_date = models.DateField()
    payd_by = models.ForeignKey(
        User,
        on_delete=models.PROTECT
    )