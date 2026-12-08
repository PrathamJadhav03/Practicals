from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Course, Enrollment


class CourseAuthAndCRUDTests(TestCase):
    def setUp(self):
        self.admin_user = User.objects.create_user(
            username='admin1', email='admin@example.com', password='Password@123', is_staff=True
        )
        self.student_user = User.objects.create_user(
            username='student1', email='student@example.com', password='Password@123', is_staff=False
        )
        self.course = Course.objects.create(
            title='Python Programming',
            description='Core Python and Django',
            instructor='Prof. Rao',
            duration='3 months',
            max_students=1,
            created_by=self.admin_user,
        )

    def test_separate_login_portals_enforce_roles(self):
        # Student cannot log into admin portal
        resp = self.client.post(reverse('admin_login'), {
            'username': 'student1',
            'password': 'Password@123',
        })
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(resp.wsgi_request.user.is_authenticated)

        # Admin cannot log into student portal
        resp = self.client.post(reverse('student_login'), {
            'username': 'admin1',
            'password': 'Password@123',
        })
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(resp.wsgi_request.user.is_authenticated)

        # Admin can log into admin portal
        resp = self.client.post(reverse('admin_login'), {
            'username': 'admin1',
            'password': 'Password@123',
        })
        self.assertEqual(resp.status_code, 302)

    def test_student_cannot_create_course(self):
        self.client.login(username='student1', password='Password@123')
        resp = self.client.post(reverse('course_create'), {
            'title': 'Hacked Course',
            'description': 'Test',
            'instructor': 'Nobody',
            'duration': '1 month',
            'max_students': 10,
        })
        self.assertEqual(resp.status_code, 302)
        self.assertFalse(Course.objects.filter(title='Hacked Course').exists())

    def test_admin_course_validation_and_creation(self):
        self.client.login(username='admin1', password='Password@123')
        # Invalid max_students=0 should fail validation
        resp = self.client.post(reverse('course_create'), {
            'title': 'Data Science',
            'description': 'ML basics',
            'instructor': 'Dr. Sharma',
            'duration': '4 months',
            'max_students': 0,
        })
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(Course.objects.filter(title='Data Science').exists())

        # Valid creation succeeds
        resp = self.client.post(reverse('course_create'), {
            'title': 'Data Science',
            'description': 'ML basics',
            'instructor': 'Dr. Sharma',
            'duration': '4 months',
            'max_students': 25,
        })
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(Course.objects.filter(title='Data Science').exists())

    def test_student_enrollment(self):
        self.client.login(username='student1', password='Password@123')
        resp = self.client.post(reverse('course_enroll', args=[self.course.pk]))
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(Enrollment.objects.filter(student=self.student_user, course=self.course).exists())
