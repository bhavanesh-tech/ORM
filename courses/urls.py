from django.urls import path
from . import views

urlpatterns = [
    path("", views.register_course, name="register_course"),
    path("view/", views.view_courses, name="view_courses"),
]
