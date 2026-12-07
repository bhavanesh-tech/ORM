from django.contrib import admin
from .models import CourseRegistration

@admin.register(CourseRegistration)
class CourseRegistrationAdmin(admin.ModelAdmin):
    list_display = ("id", "student_name", "email", "department", "course_name", "semester", "status")
    search_fields = ("student_name", "email", "course_name")
    list_filter = ("department", "course_name", "semester", "status")
