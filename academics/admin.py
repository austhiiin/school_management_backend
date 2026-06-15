from django.contrib import admin
from .models import Subject, VerifiedStudentID, TeachingLoad
from .models import Subject, VerifiedStudentID, TeachingLoad, RatingSheet

@admin.register(RatingSheet)
class RatingSheetAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'teaching_load', 'grade', 'status')
    list_filter = ('status', 'teaching_load__subject')
    search_fields = ('student_id',)

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('code', 'name')
    search_fields = ('code', 'name')


@admin.register(VerifiedStudentID)
class VerifiedStudentIDAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'is_claimed')
    list_filter = ('is_claimed',)
    search_fields = ('student_id',)


@admin.register(TeachingLoad)
class TeachingLoadAdmin(admin.ModelAdmin):
    list_display = ('teacher', 'subject', 'schedule')
    list_filter = ('subject',)