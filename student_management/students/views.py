
from django.shortcuts import render, redirect, get_object_or_404
from django.db import models
from .models import Student, Attendance, Marks


# Student Registration
def register_student(request):
    error = ""

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        course = request.POST.get("course")
        date_of_birth = request.POST.get("date_of_birth")

        if Student.objects.filter(email=email).exists():
            error = "This email address is already registered."
        else:
            Student.objects.create(
                name=name,
                email=email,
                phone=phone,
                course=course,
                date_of_birth=date_of_birth
            )
            return redirect("student_list")

    return render(request, "student_form.html", {
        "error": error
    })

# Student List and Search
def student_list(request):
    query = request.GET.get("search")
    students = Student.objects.all().order_by("-id")

    if query:
        students = students.filter(
            models.Q(name__icontains=query) |
            models.Q(email__icontains=query) |
            models.Q(course__icontains=query)
        )

    return render(request, "student_list.html", {
        "students": students,
        "query": query
    })


# Edit Student
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.email = request.POST.get("email")
        student.phone = request.POST.get("phone")
        student.course = request.POST.get("course")
        student.date_of_birth = request.POST.get("date_of_birth")
        student.save()

        return redirect("student_list")

    return render(request, "edit_student.html", {
        "student": student
    })


# Delete Student
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        return redirect("student_list")

    return render(request, "delete_student.html", {
        "student": student
    })


# Mark Attendance with Duplicate Validation
def mark_attendance(request):
    students = Student.objects.all()
    error = ""

    if request.method == "POST":
        student_id = request.POST.get("student")
        date = request.POST.get("date")
        status = request.POST.get("status")

        already_exists = Attendance.objects.filter(
            student_id=student_id,
            date=date
        ).exists()

        if already_exists:
            error = "Attendance already marked for this student on this date."
        else:
            Attendance.objects.create(
                student_id=student_id,
                date=date,
                status=status
            )
            return redirect("mark_attendance")

    return render(request, "attendance.html", {
        "students": students,
        "error": error
    })


# Attendance Records
def attendance_list(request):
    records = Attendance.objects.all().order_by("-date")

    return render(request, "attendance_list.html", {
        "records": records
    })


# Add Marks with Validation
def add_marks(request):
    students = Student.objects.all()
    error = ""

    if request.method == "POST":
        try:
            total_marks = int(request.POST.get("total_marks"))
            obtained_marks = int(request.POST.get("obtained_marks"))

            student_id = request.POST.get("student")
            subject = request.POST.get("subject")

            if total_marks <= 0:
                error = "Total marks must be greater than zero."

            elif obtained_marks < 0:
                error = "Obtained marks cannot be negative."

            elif obtained_marks > total_marks:
                error = "Obtained marks cannot exceed total marks."

            else:
                Marks.objects.create(
                    student_id=student_id,
                    subject=subject,
                    total_marks=total_marks,
                    obtained_marks=obtained_marks
                )
                return redirect("add_marks")

        except (ValueError, TypeError):
            error = "Please enter valid marks."

    return render(request, "marks.html", {
        "students": students,
        "error": error
    })


# Marks Report with Percentage and Grade
def marks_list(request):
    marks = Marks.objects.all().order_by("student__name")

    for mark in marks:
        if mark.total_marks > 0:
            percentage = (
                mark.obtained_marks / mark.total_marks
            ) * 100

            mark.percentage = round(percentage, 2)

            if percentage >= 90:
                mark.grade = "A+"
            elif percentage >= 80:
                mark.grade = "A"
            elif percentage >= 70:
                mark.grade = "B"
            elif percentage >= 60:
                mark.grade = "C"
            elif percentage >= 40:
                mark.grade = "D"
            else:
                mark.grade = "F"
        else:
            mark.percentage = 0
            mark.grade = "N/A"

    return render(request, "marks_list.html", {
        "marks": marks
    })


# Dashboard
def dashboard(request):
    total_students = Student.objects.count()
    total_attendance = Attendance.objects.count()
    total_marks = Marks.objects.count()

    return render(request, "dashboard.html", {
        "total_students": total_students,
        "total_attendance": total_attendance,
        "total_marks": total_marks
    })
