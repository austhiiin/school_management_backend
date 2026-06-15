from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError


class Subject(models.Model):
    """
    Represents a school subject (e.g. Mathematics, English).
    Required by TeachingLoad below.
    """
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.code} - {self.name}"


class VerifiedStudentID(models.Model):
    """
    A pre-approved student ID issued by the school admin.
    Students register using one of these IDs; once a student
    account is linked to it, is_claimed becomes True.
    """
    student_id = models.CharField(max_length=50, primary_key=True)
    is_claimed = models.BooleanField(default=False)

    def __str__(self):
        return self.student_id


class TeachingLoad(models.Model):
    """
    Assigns a teacher to teach a specific subject on a given schedule.
    """
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='teaching_loads',
        limit_choices_to={'is_teacher': True},
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='teaching_loads',
    )
    schedule = models.TextField()

    def __str__(self):
        return f"{self.teacher} - {self.subject} ({self.schedule})"
    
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


class RatingSheet(models.Model):
    STATUS_CHOICES = [
        ('DRAFT', 'Draft'),
        ('SUBMITTED', 'Submitted'),
        ('PUBLISHED', 'Published'),
    ]

    teaching_load = models.ForeignKey(
        TeachingLoad,
        on_delete=models.CASCADE,
        related_name='rating_sheets',
    )
    student_id = models.CharField(max_length=50)
    grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='DRAFT',
    )

    class Meta:
        unique_together = ('teaching_load', 'student_id')

    def __str__(self):
        return f"{self.student_id} - {self.teaching_load} ({self.status})"

    def clean(self):
        super().clean()

        if self.pk:
            try:
                original = RatingSheet.objects.get(pk=self.pk)
            except RatingSheet.DoesNotExist:
                original = None

            if original and original.status == 'SUBMITTED':
                editing_user = getattr(self, '_editing_user', None)

                if editing_user is None:
                    raise ValidationError(
                        "Cannot determine editing user; submitted rating "
                        "sheets are locked."
                    )

                if not getattr(editing_user, 'is_admin', False):
                    raise ValidationError(
                        "This rating sheet has already been submitted and "
                        "is locked. Only an admin can modify it."
                    )