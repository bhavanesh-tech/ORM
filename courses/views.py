from django.shortcuts import render, redirect
from django.contrib import messages
from .models import CourseRegistration

def register_course(request):
    if request.method == "POST":
        CourseRegistration.objects.create(
            student_name=request.POST["student_name"],
            email=request.POST["email"],
            department=request.POST["department"],
            course_name=request.POST["course_name"],
            semester=request.POST["semester"],
            phone_number=request.POST["phone_number"],
        )
        messages.success(request, "Course registration submitted successfully.")
        return redirect("view_courses")

    return render(request, "courses/register.html")


def view_courses(request):
    students = CourseRegistration.objects.all().order_by("id")
    return render(request, "courses/view_courses.html", {"students": students})
