import secrets
from django.shortcuts import redirect , get_object_or_404 , render
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)
from django.contrib import messages
from account.models import User
from academics.models import AcademicYear 
from .models import Student, Parent , Enrollment ,SchoolClass
from .forms import StudentForm , EnrollmentBulkForm
from academics.mixins import AdminRequiredMixin
from django.views import View

class StudentListView(AdminRequiredMixin, ListView):
    model = Student
    template_name = "students/list.html"
    context_object_name = "students"
    
class StudentCreateView(AdminRequiredMixin, CreateView):

    model = Student
    form_class = StudentForm
    template_name = "students/form.html"
    success_url = reverse_lazy("student_list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["parents"] = Parent.objects.select_related("user").all()
        return context

    def form_valid(self, form):

        # ===== 1. créer ou récupérer parent =====
        existing_phone = self.request.POST.get("existing_parent_phone")

        if existing_phone:
            user = User.objects.filter(phone=existing_phone, role="PARENT").first()
            if not user:
                form.add_error(None, "Parent existant introuvable.")
                return self.form_invalid(form)

            try:
                parent = user.parent_profile
            except Parent.DoesNotExist:
                form.add_error(None, "Le parent sélectionné n'a pas de profil parent.")
                return self.form_invalid(form)

        else:
            parent_phone = self.request.POST.get("parent_phone")
            if not parent_phone:
                form.add_error("parent_phone", "Le téléphone du parent est requis.")
                return self.form_invalid(form)

            password = "12345678"
            user = User.objects.create_user(
            username=parent_phone,
            phone=parent_phone,
            email=f"{parent_phone}@parent.local",
            first_name=self.request.POST.get("parent_first_name"),
            last_name=self.request.POST.get("parent_last_name"),
            password=password,
            role="PARENT",
            force_password_change=True,
        )
            parent = Parent.objects.create(user=user)

        # ===== 2. créer student =====
        student = form.save(commit=False)
        student.parent = parent
        student.save()

        return redirect(self.success_url)
    
class StudentUpdateView(AdminRequiredMixin, UpdateView):
        model = Student
        form_class = StudentForm
        template_name = "students/form.html"
        success_url = reverse_lazy("student_list")
        
class StudentDeleteView(AdminRequiredMixin, DeleteView):
        model = Student
        template_name = "students/delete.html"
        success_url = reverse_lazy("student_list")
class EnrollmentListView(
    AdminRequiredMixin,
    ListView
):

    model = Enrollment

    template_name = "students/enrollment/list.html"

    context_object_name = "enrollments"

    paginate_by = 20

    def get_queryset(self):

        active_year = AcademicYear.objects.get(
            is_active=True
        )

        return Enrollment.objects.filter(
            academic_year=active_year
        ).select_related(
            "student",
            "school_class",
            "academic_year",
            "student__parent",
        )

class EnrollmentBulkCreateView(AdminRequiredMixin, View):

    def get(self, request):

        classes = SchoolClass.objects.all()

        return render(request, "students/enrollment/bulk_form.html", {
            "classes": classes
        })

    def post(self, request):

        class_id = request.POST.get("school_class")

        student_ids = request.POST.getlist("students")

        school_class = SchoolClass.objects.get(id=class_id)

        active_year = AcademicYear.objects.get(is_active=True)

        students = Student.objects.filter(id__in=student_ids)

        for s in students:

            Enrollment.objects.create(
                student=s,
                school_class=school_class,
                academic_year=active_year,
                status="ACTIVE"
            )

        return redirect("enrollment_list")
class EnrollmentUpdateView(AdminRequiredMixin, UpdateView):

    model = Enrollment

    fields = [
        "school_class",
        "status",
    ]

    template_name = "students/enrollment/form.html"

    success_url = reverse_lazy("enrollment_list")

    def form_valid(self, form):

        messages.success(
            self.request,
            "Inscription mise à jour."
        )

        return super().form_valid(form)
    
class EnrollmentDeleteView(AdminRequiredMixin, DeleteView):

    model = Enrollment

    template_name = "students/enrollment/delete.html"

    success_url = reverse_lazy("enrollment_list")

    def delete(self, request, *args, **kwargs):

        messages.success(
            self.request,
            "Inscription supprimée."
        )

        return super().delete(request, *args, **kwargs)
    
