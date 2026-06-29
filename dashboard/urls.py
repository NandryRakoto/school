from django.urls import path
from .views import (
    dashboard_admin,
    dashboard_accountant,
    dashboard_parent,
    dashboard_supervisor,
    dashboard_teacher,
)

urlpatterns = [
    path(
        "dashboard_admin/",
        dashboard_admin,
        name="dashboard_admin"
    ),
    path(
        "dashboard_accountant/",
        dashboard_accountant,
        name="dashboard_accountant"
    ),
    path(
        "dashboard_supervisor/",
        dashboard_supervisor,
        name="dashboard_supervisor"
    ),
    path(
        "dashboard_teacher/",
        dashboard_teacher,
        name="dashboard_teacher",
    ),
    path(
        "dashboard_parent/",
        dashboard_parent,
        name="dashboard_parent"
    )
]