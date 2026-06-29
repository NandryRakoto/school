from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from academics.models import AcademicYear, SchoolClass, Subject, Teacher, TeachingAssignment


class TeachingAssignmentViewsTests(TestCase):
    def setUp(self):
        self.admin_user = get_user_model().objects.create_user(
            username="admin",
            email="admin@example.com",
            password="secret123",
            role="ADMIN",
            phone="123456789",
        )
        self.teacher_user = get_user_model().objects.create_user(
            username="teacher1",
            email="teacher@example.com",
            password="secret123",
            role="TEACHER",
            phone="987654321",
        )
        self.active_year = AcademicYear.objects.create(
            name="2024-2025",
            start_date="2024-09-01",
            end_date="2025-06-30",
            is_active=True,
        )
        self.school_class = SchoolClass.objects.create(
            name="6A",
            level="6e",
            academin_year=self.active_year,
        )
        self.subject = Subject.objects.create(name="Math", code="MAT", coefficient=2)
        self.teacher = Teacher.objects.create(
            user=self.teacher_user,
            salary=120000,
            hire_date="2020-01-01",
        )
        self.client.force_login(self.admin_user)

    def test_assignment_list_shows_assignments_for_active_year(self):
        TeachingAssignment.objects.create(
            teacher=self.teacher,
            subject=self.subject,
            school_class=self.school_class,
            academic_year=self.active_year,
        )

        response = self.client.get(reverse("assignment_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Math")
        self.assertContains(response, "6A")

    def test_assignment_create_uses_active_year_automatically(self):
        response = self.client.get(reverse("assignment_create"))

        self.assertEqual(response.status_code, 200)
        self.assertNotIn("academic_year", response.context["form"].fields)

        response = self.client.post(
            reverse("assignment_create"),
            {
                "teacher": self.teacher.pk,
                "school_class": self.school_class.pk,
                "subject": self.subject.pk,
            },
            follow=True,
        )

        self.assertRedirects(response, reverse("assignment_list"))
        assignment = TeachingAssignment.objects.get()
        self.assertEqual(assignment.academic_year, self.active_year)
