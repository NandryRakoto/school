from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required , user_passes_test
from students.models import Student
from academics.models import Teacher , SchoolClass ,AcademicYear
def admin_check(user):
    return user.is_authenticated and user.role == 'ADMIN'

def parent_check(user):
    return user.is_authenticated and user.role == 'PARENT'

def teacher_check(user):
    return user.is_authenticated and user.role == 'TEACHER'

def accountant_check(user):
    return user.is_authenticated and user.role == 'ACCOUNTANT'

def supervisor_check(user):
    return user.is_authenticated and user.role == 'SUPERVISOR'

@login_required
@user_passes_test(admin_check)
def dashboard_admin(request):
    
    nombre_eleve_actif =  Student.objects.filter(status="ACTIVE").count()
    nombre_eleve_diplome =  Student.objects.filter(status="GRADUATED").count()
    nombre_eleve_pre =  Student.objects.filter(status="PRE_REGISTERED").count()
    nombre_classe =  SchoolClass.objects.all().count()
    nombre_enseignant =  Teacher.objects.all().count()
    annee_actif = AcademicYear.objects.filter(is_active=True).first()
    return render(
        request,
        "dashboard/dashboard_admin.html",
        {
            "nombre_eleve_actif" : nombre_eleve_actif,
            "nombre_eleve_diplome" : nombre_eleve_diplome,
            "nombre_eleve_pre" : nombre_eleve_pre,
            "nombre_classe" : nombre_classe,
            "nombre_enseignant" : nombre_enseignant,
            "annee_actif" : annee_actif
        }
    )

@login_required
@user_passes_test(supervisor_check)
def dashboard_supervisor(request):
    return render(
        request,
        "dashboard/dashboard_supervisor.html"
    )
    
@login_required
@user_passes_test(teacher_check)
def dashboard_teacher(request):
    return render(
        request,
        "dashboard/dashboard_teacher.html"
    )
@login_required
@user_passes_test(parent_check)
def dashboard_parent(request):
    return render(
        request,
        "dashboard/dashboard_parent.html"
    )

@login_required
@user_passes_test(accountant_check) 
def dashboard_accountant(request):
    return render(
        request,
        "dashboard/dashboard_accountant.html"
    )
    


    