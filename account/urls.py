from django.urls import path
from .views import(
    login_views,
    redirect_by_role,
    logout_view
)

urlpatterns = [
    path(
        "login/",
        login_views,
        name="login"
    ),
    path(
        "logout/",
        logout_view,
        name="logout"
    ),
    path(
        "redirect/",
        redirect_by_role,
        name="redirect_by_role"
    )
]