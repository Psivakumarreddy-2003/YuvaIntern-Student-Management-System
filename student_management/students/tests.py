
from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Student, Attendance, Marks


class StudentManagementTestCase(TestCase):

    def setUp(self):
        self.student = Student.objects.create(
            name="Test Student",
            email="test.student@example.com",
            phone="9876543210",
            course="Python",
            date_of_birth=date(2003, 5, 15)
        )

    def test_student_model_creation(self):
        self.assertEqual(Student.objects.count(), 1)

    def test_registration_page_load(self):
        response = self.client.get(reverse("register_student"))
        self.assertEqual(response.status_code, 200)

    def test_valid_student_registration(self):
        response = self.client.post(reverse("register_student"), {
            "name": "New Student",
            "email": "new.student@example.com",
            "phone": "9876543211",
            "course": "Java",
            "date_of_birth": "2002-06-10",
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Student.objects.filter(email="new.student@example.com").exists()
        )

    def test_duplicate_email_rejected(self):
        response = self.client.post(reverse("register_student"), {
            "name": "Duplicate Student",
            "email": "test.student@example.com",
            "phone": "9876543212",
            "course": "Python",
            "date_of_birth": "2003-05-15",
        })
        self.assertEqual(Student.objects.filter(
            email="test.student@example.com"
        ).count(), 1)

    def test_student_list_page(self):
        response = self.client.get(reverse("student_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Student")

    def test_student_search(self):
        response = self.client.get(
            reverse("student_list"), {"search": "Test Student"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Student")

    def test_student_edit(self):
        response = self.client.post(
            reverse("edit_student", args=[self.student.id]), {
                "name": "Updated Student",
                "email": "test.student@example.com",
                "phone": "9876543210",
                "course": "Python",
                "date_of_birth": "2003-05-15",
            }
        )
        self.student.refresh_from_db()
        self.assertEqual(self.student.name, "Updated Student")

    def test_student_delete(self):
        response = self.client.post(
            reverse("delete_student", args=[self.student.id])
        )
        self.assertFalse(Student.objects.filter(
            id=self.student.id
        ).exists())

    def test_attendance_creation(self):
        response = self.client.post(reverse("mark_attendance"), {
            "student": self.student.id,
            "date": "2026-12-10",
            "status": "Present",
        })
        self.assertTrue(
            Attendance.objects.filter(student=self.student).exists()
        )

    def test_duplicate_attendance_rejected(self):
        Attendance.objects.create(
            student=self.student,
            date=date(2026, 12, 10),
            status="Present"
        )
        response = self.client.post(reverse("mark_attendance"), {
            "student": self.student.id,
            "date": "2026-12-10",
            "status": "Absent",
        })
        self.assertEqual(
            Attendance.objects.filter(
                student=self.student,
                date=date(2026, 12, 10)
            ).count(), 1
        )

    def test_attendance_list_page(self):
        response = self.client.get(reverse("attendance_list"))
        self.assertEqual(response.status_code, 200)

    def test_valid_marks_creation(self):
        response = self.client.post(reverse("add_marks"), {
            "student": self.student.id,
            "subject": "Python",
            "total_marks": 100,
            "obtained_marks": 95,
        })
        self.assertTrue(
            Marks.objects.filter(student=self.student).exists()
        )

    def test_marks_greater_than_total(self):
        response = self.client.post(reverse("add_marks"), {
            "student": self.student.id,
            "subject": "Python",
            "total_marks": 100,
            "obtained_marks": 120,
        })
        self.assertFalse(
            Marks.objects.filter(
                student=self.student, obtained_marks=120
            ).exists()
        )

    def test_zero_total_marks(self):
        response = self.client.post(reverse("add_marks"), {
            "student": self.student.id,
            "subject": "Python",
            "total_marks": 0,
            "obtained_marks": 0,
        })
        self.assertFalse(
            Marks.objects.filter(
                student=self.student, subject="Python"
            ).exists()
        )

    def test_negative_obtained_marks(self):
        response = self.client.post(reverse("add_marks"), {
            "student": self.student.id,
            "subject": "Python",
            "total_marks": 100,
            "obtained_marks": -10,
        })
        self.assertFalse(
            Marks.objects.filter(
                student=self.student, obtained_marks=-10
            ).exists()
        )

    def test_marks_report_page(self):
        response = self.client.get(reverse("marks_list"))
        self.assertEqual(response.status_code, 200)

    def test_dashboard_page(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)

    def test_complete_workflow(self):
        Attendance.objects.create(
            student=self.student,
            date=date(2026, 12, 10),
            status="Present"
        )
        Marks.objects.create(
            student=self.student,
            subject="Python",
            total_marks=100,
            obtained_marks=95
        )

        self.assertEqual(Student.objects.count(), 1)
        self.assertEqual(Attendance.objects.count(), 1)
        self.assertEqual(Marks.objects.count(), 1)
