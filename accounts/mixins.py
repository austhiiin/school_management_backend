from django.contrib.auth.mixins import UserPassesTestMixin


class AdminRequiredMixin(UserPassesTestMixin):
    """
    Restricts access to views to users with is_admin=True.
    Use this by adding it to a class-based view's inheritance list,
    e.g. class MyView(AdminRequiredMixin, View): ...
    """

    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_admin

    def handle_no_permission(self):
        from django.contrib.auth.views import redirect_to_login
        if not self.request.user.is_authenticated:
            return redirect_to_login(self.request.get_full_path())
        from django.core.exceptions import PermissionDenied
        raise PermissionDenied("You do not have permission to access this page.")


class TeacherRequiredMixin(UserPassesTestMixin):
    """
    Restricts access to views to users with is_teacher=True.
    """

    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_teacher

    def handle_no_permission(self):
        from django.contrib.auth.views import redirect_to_login
        if not self.request.user.is_authenticated:
            return redirect_to_login(self.request.get_full_path())
        from django.core.exceptions import PermissionDenied
        raise PermissionDenied("You do not have permission to access this page.")