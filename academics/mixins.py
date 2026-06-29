from django.contrib.auth.mixins import UserPassesTestMixin


class AdminRequiredMixin(UserPassesTestMixin):

    def test_func(self):
        return (
            self.request.user.is_authenticated and
            self.request.user.role == 'ADMIN'
        )


class ActiveAcademicYearMixin:
    academic_year_field_name = "academin_year"

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.filter(**{f"{self.academic_year_field_name}__is_active": True})