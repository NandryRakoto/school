from django.shortcuts import render,redirect
from django.views.generic import ListView , CreateView , UpdateView , DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import AcademicYear, SchoolClass , Subject ,Teacher , TeachingAssignment
from .mixins import AdminRequiredMixin , ActiveAcademicYearMixin
from .forms import TeacherForm
import secrets
from django.contrib import messages

from django.contrib.auth import get_user_model

class AcademicYearListView(
    AdminRequiredMixin,
    ListView
):
    model = AcademicYear
    template_name = "academics/year_list.html"
    context_object_name = "years"

class AcademicYearCreateView(
    AdminRequiredMixin,
    CreateView
):
    model = AcademicYear
    fields = ["name", "start_date", "end_date" ,"is_active"]
    template_name = "academics/year_form.html"
    success_url = reverse_lazy("year_list")
    
class AcademicYearUpdateView(
    AdminRequiredMixin,
    UpdateView
):
    model = AcademicYear
    fields = ["name", "start_date", "end_date" ,"is_active"]
    template_name = "academics/year_form.html"
    success_url = reverse_lazy("year_list")
    
class AcademicYearDeleteView(
    AdminRequiredMixin,
    DeleteView
):
    model = AcademicYear
    template_name = "academics/year_confirm_delete.html"
    success_url = reverse_lazy("year_list")
    
class SchoolClassListView(
    AdminRequiredMixin,
    ActiveAcademicYearMixin,
    ListView
):
    model = SchoolClass
    template_name = "academics/schoolClass_list.html"
    context_object_name = "schoolClass"
    
class SchoolClassCreateView(
    AdminRequiredMixin,
    CreateView
):
    model = SchoolClass
    template_name = "academics/schoolClass_form.html"
    fields = ["name","level","academin_year"]
    success_url =reverse_lazy("school_list")
    
class SchoolClassUpdateView(
    AdminRequiredMixin,
    UpdateView
):
    model = SchoolClass
    fields = ["name","level","academin_year"]
    template_name = "academics/schoolClass_form.html"
    success_url = reverse_lazy("school_list")
    
class SchoolClassDeleteView(
    AdminRequiredMixin,
    DeleteView
):
    model = SchoolClass
    template_name = "academics/school_confirm_delete.html"
    success_url = reverse_lazy("school_list")
    
#Sujets
class SubjectListView(
    AdminRequiredMixin,
    ListView
):
    model = Subject
    template_name = "academics/subject_list.html"
    context_object_name = "subjects"

class SubjectCreateView(
    AdminRequiredMixin,
    CreateView
):
    model = Subject
    template_name = "academics/subject_form.html"
    fields = ["name" , "code" , "coefficient"]
    success_url = reverse_lazy('Subject_list')
    
class SubjectUpdateView(
    AdminRequiredMixin,
    UpdateView
):
    model = Subject
    template_name='academics/subject_form.html'
    fields = ["name" , "code" , "coefficient"]
    success_url = reverse_lazy('Subject_list')

class SubjectDeleteView(
    AdminRequiredMixin,
    DeleteView
):
    model = Subject
    template_name='academics/Subject_confirm_delete.html'
    success_url =  reverse_lazy('Subject_list')

class TeacherListView(
    AdminRequiredMixin,
    ListView
):
    model = Teacher
    template_name = "academics/teacher_list.html"
    context_object_name = "teachers"
User = get_user_model()

class TeacherCreateView(
    AdminRequiredMixin,
    CreateView
):
    model = Teacher
    form_class = TeacherForm
    template_name='academics/teacher_form.html'
    success_url = reverse_lazy("teacher_list")
    
    def form_valid(self, form):
        password = form.cleaned_data.get("password") or secrets.token_urlsafe(10)

        user = User.objects.create_user(
            username=form.cleaned_data["username"],
            first_name=form.cleaned_data["first_name"],
            last_name=form.cleaned_data["last_name"],
            email=form.cleaned_data["email"],
            phone=form.cleaned_data["phone"],
            password=password,
            role="TEACHER",
        )
        self.object = form.save(commit=False)
        self.object.user = user
        
        self.object.save()
        
        return redirect(
            self.success_url
        )
        
class TeacherUpdateView(
    AdminRequiredMixin,
    UpdateView
):
    model = Teacher
    form_class = TeacherForm
    template_name = "academics/teacher_form.html"
    success_url = reverse_lazy("teacher_list")

    def form_valid(self, form):
        teacher = form.save(commit=False)

        user = teacher.user

        user.username = form.cleaned_data["username"]
        user.first_name = form.cleaned_data["first_name"]
        user.last_name = form.cleaned_data["last_name"]
        user.email = form.cleaned_data["email"]
        user.phone = form.cleaned_data["phone"]

        user.save()
        teacher.save()
        
        return redirect(self.success_url)

    def get_initial(self):
        initial = super().get_initial() or {}
        teacher = self.get_object()
        user = getattr(teacher, 'user', None)
        if user:
            initial.update({
                'username': user.username,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'email': user.email,
                'phone': getattr(user, 'phone', ''),
            })
        return initial

class TeacherDeleteView(
    AdminRequiredMixin,
    DeleteView
):
    model = Teacher
    template_name = "academics/teacher_confirm_delete.html"
    success_url =  reverse_lazy('teacher_list')

    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        user = getattr(self.object, 'user', None)
        response = super().delete(request, *args, **kwargs)
        if user:
            user.delete()
        return response
    
class TeacherAssignmentListView(
    AdminRequiredMixin,
    ActiveAcademicYearMixin,
    ListView,
):
    model = TeachingAssignment
    template_name = "academics/assignements/assignement.html"
    context_object_name = "assignments"
    paginate_by = 20
    academic_year_field_name = "academic_year"


class TeacherAssignmentCreateView(
    AdminRequiredMixin,
    CreateView
):
    model = TeachingAssignment
    fields = [
        "teacher",
        "school_class",
        "subject",
    ]
    template_name = "academics/assignements/form.html"
    success_url = reverse_lazy('assignment_list')

    def form_valid(self, form):
        try:
            active_year = AcademicYear.objects.get(is_active=True)
        except AcademicYear.DoesNotExist:
            form.add_error(None, "Aucune année scolaire active")
            return self.form_invalid(form)

        self.object = form.save(commit=False)
        self.object.academic_year = active_year
        self.object.save()

        messages.success(
            self.request,
            "Affectation créee avec succées"
        )
        return super().form_valid(form)
    
class TeacherAssignementUpdateView(
    AdminRequiredMixin,
    UpdateView
):
    model = TeachingAssignment
    fields = [
        "teacher",
        "school_class",
        "subject",
    ]
    template_name = "academics/assignements/form.html"
    success_url = reverse_lazy('assignment_list')

    def get_queryset(self):
        active_year = AcademicYear.objects.get(is_active=True)

        return TeachingAssignment.objects.filter(
            academic_year=active_year
        ).select_related(
            "teacher",
            "subject",
            "school_class",
            "academic_year",
        )


class TeacherAssignementDeleteView(
    AdminRequiredMixin,
    DeleteView
):
    model = TeachingAssignment
    template_name = "academics/assignements/delete_confirm.html"
    success_url = reverse_lazy('assignment_list')