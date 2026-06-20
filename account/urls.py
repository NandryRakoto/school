from django.urls import path
from .views import(
    login_views,
    redirect_by_role
)

urlpatterns = [
    path(
        "login/",
        login_views,
        name="login"
    ),
    path(
        "redirect/",
        redirect_by_role,
        name="redirect_by_role"
    )
]