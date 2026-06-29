from django.urls import path
from .views import (
    StudentListView,
    StudentCreateView,
    StudentUpdateView,
    StudentDeleteView,
    EnrollmentListView,EnrollmentListView,
    EnrollmentUpdateView,
    EnrollmentDeleteView,
    EnrollmentBulkCreateView,
)

urlpatterns = [
    path("", StudentListView.as_view(), name="student_list"),
    path("create/", StudentCreateView.as_view(), name="student_create"),
    path("update/<int:pk>/", StudentUpdateView.as_view(), name="student_update"),
    path("delete/<int:pk>/", StudentDeleteView.as_view(), name="student_delete"),
     # LISTE (année active)
    path(
        "enrollments/",
        EnrollmentListView.as_view(),
        name="enrollment_list"
    ),

    # CREATE SINGLE (optionnel, tu peux le garder ou non)

    # UPDATE
    path(
        "enrollments/<int:pk>/update/",
        EnrollmentUpdateView.as_view(),
        name="enrollment_update"
    ),

    # DELETE
    path(
        "enrollments/<int:pk>/delete/",
        EnrollmentDeleteView.as_view(),
        name="enrollment_delete"
    ),

    # BULK (UX principale)
    path(
        "enrollments/bulk/",
        EnrollmentBulkCreateView.as_view(),
        name="enrollment_bulk_create"
    ),
]