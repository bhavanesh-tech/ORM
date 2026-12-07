from django.db import models

class CourseRegistration(models.Model):
    student_name = models.CharField(max_length=100)
    email = models.EmailField()
    department = models.CharField(max_length=100)
    course_name = models.CharField(max_length=100)
    semester = models.PositiveSmallIntegerField()
    phone_number = models.CharField(max_length=15)
    registration_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, default="Registered")

    def __str__(self):
        return f"{self.student_name} - {self.course_name}"
