from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Role Flags', {'fields': ('is_admin', 'is_teacher', 'is_student')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Role Flags', {'fields': ('is_admin', 'is_teacher', 'is_student')}),
    )


admin.site.register(CustomUser, CustomUserAdmin)