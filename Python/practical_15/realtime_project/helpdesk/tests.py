from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Ticket, Message, Notification


class HelpdeskRESTAPITests(APITestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(
            username='alice', email='alice@example.com', password='Password@123'
        )
        self.user2 = User.objects.create_user(
            username='agent', email='agent@example.com', password='Password@123'
        )
        self.ticket = Ticket.objects.create(
            title='Login Issue',
            description='Unable to reset password',
            priority='high',
            created_by=self.user1,
        )

    def test_unauthenticated_ticket_access_denied(self):
        response = self.client.get('/api/tickets/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_user_registration_and_me_endpoint(self):
        reg_resp = self.client.post('/api/users/', {
            'username': 'charlie',
            'email': 'charlie@example.com',
            'password': 'StrongPassword123',
        })
        self.assertEqual(reg_resp.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='charlie').exists())

        self.client.force_authenticate(user=self.user1)
        me_resp = self.client.get('/api/users/me/')
        self.assertEqual(me_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(me_resp.data['username'], 'alice')

    def test_ticket_crud_and_add_message_triggers_notification(self):
        self.client.force_authenticate(user=self.user1)
        create_resp = self.client.post('/api/tickets/', {
            'title': 'VPN Not Connecting',
            'description': 'Error 619 on Windows',
            'priority': 'medium',
        })
        self.assertEqual(create_resp.status_code, status.HTTP_201_CREATED)
        ticket_id = create_resp.data['id']

        # Agent replies to Alice's ticket -> should create Notification for Alice
        self.client.force_authenticate(user=self.user2)
        msg_resp = self.client.post(f'/api/tickets/{ticket_id}/add_message/', {
            'content': 'Please restart the VPN client and retry.',
        })
        self.assertEqual(msg_resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Message.objects.filter(ticket_id=ticket_id).count(), 1)
        self.assertEqual(Notification.objects.filter(user=self.user1, is_read=False).count(), 1)

    def test_messages_api_blank_validation(self):
        self.client.force_authenticate(user=self.user1)
        resp = self.client.post('/api/messages/', {
            'ticket': self.ticket.id,
            'content': '   ',
        })
        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)

    def test_notifications_mark_all_read(self):
        Notification.objects.create(user=self.user1, message='Test notification')
        self.client.force_authenticate(user=self.user1)

        unread_resp = self.client.get('/api/notifications/?unread=true')
        self.assertEqual(unread_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(unread_resp.data['count'], 1)

        mark_resp = self.client.post('/api/notifications/mark_all_read/')
        self.assertEqual(mark_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(mark_resp.data['updated'], 1)
        self.assertEqual(Notification.objects.filter(user=self.user1, is_read=False).count(), 0)
