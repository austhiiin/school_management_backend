from django.contrib.auth.decorators import user_passes_test


def admin_required(view_func):
    """
    Decorator for function-based views.
    Redirects to login if not authenticated, raises 403 if not an admin.
    Usage:
        @admin_required
        def my_view(request):
            ...
    """
    return user_passes_test(
        lambda user: user.is_authenticated and user.is_admin,
        login_url='login'
    )(view_func)


def teacher_required(view_func):
    """
    Decorator for function-based views.
    Redirects to login if not authenticated, raises 403 if not a teacher.
    Usage:
        @teacher_required
        def my_view(request):
            ...
    """
    return user_passes_test(
        lambda user: user.is_authenticated and user.is_teacher,
        login_url='login'
    )(view_func)