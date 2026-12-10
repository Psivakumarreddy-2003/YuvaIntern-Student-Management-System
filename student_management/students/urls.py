

from django.urls import path
from . import views

urlpatterns = [
    path("", views.register_student, name="register_student"),
    path("students/", views.student_list, name="student_list"),
    path("students/edit/<int:id>/", views.edit_student, name="edit_student"),
    path("students/delete/<int:id>/", views.delete_student, name="delete_student"),
    path("attendance/", views.mark_attendance, name="mark_attendance"),
    path("attendance/records/", views.attendance_list, name="attendance_list"),
    path("marks/add/", views.add_marks, name="add_marks"),
    path("marks/records/", views.marks_list, name="marks_list"),
    path("dashboard/", views.dashboard, name="dashboard"),
]
