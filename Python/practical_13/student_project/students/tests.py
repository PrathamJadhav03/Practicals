from django.test import TestCase
from django.urls import reverse
from .models import Student


class StudentCRUDTests(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            student_id='MCA001',
            name='Pratham Jadhav',
            email='pratham@example.com',
            course='MCA',
            semester=2,
            marks=88.5,
            phone='9876543210',
            address='Pune'
        )

    def test_student_list_view(self):
        response = self.client.get(reverse('student_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Pratham Jadhav')

    def test_student_add_view(self):
        response = self.client.post(reverse('student_add'), {
            'student_id': 'MCA002',
            'name': 'Rahul Sharma',
            'email': 'rahul@example.com',
            'course': 'MCA',
            'semester': 2,
            'marks': 76.0,
            'phone': '8765432109',
            'address': 'Mumbai'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Student.objects.filter(student_id='MCA002').exists())

    def test_student_invalid_marks_rejected(self):
        response = self.client.post(reverse('student_add'), {
            'student_id': 'MCA003',
            'name': 'Test User',
            'email': 'test@example.com',
            'course': 'MCA',
            'semester': 2,
            'marks': 150.0,
            'phone': '9876543210',
            'address': 'Pune'
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Student.objects.filter(student_id='MCA003').exists())

    def test_student_search_view(self):
        response = self.client.get(reverse('student_search'), {'query': 'Pratham'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'MCA001')

    def test_student_update_and_delete(self):
        response = self.client.post(reverse('student_update', args=[self.student.pk]), {
            'student_id': 'MCA001',
            'name': 'Pratham S Jadhav',
            'email': 'pratham@example.com',
            'course': 'MCA',
            'semester': 3,
            'marks': 90.0,
            'phone': '9876543210',
            'address': 'Pune'
        })
        self.assertEqual(response.status_code, 302)
        self.student.refresh_from_db()
        self.assertEqual(self.student.name, 'Pratham S Jadhav')

        del_resp = self.client.post(reverse('student_delete', args=[self.student.pk]))
        self.assertEqual(del_resp.status_code, 302)
        self.assertFalse(Student.objects.filter(pk=self.student.pk).exists())
