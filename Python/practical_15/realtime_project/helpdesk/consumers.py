import json
from datetime import datetime
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async


class ChatConsumer(AsyncWebsocketConsumer):
    """
    WebSocket consumer for real-time help desk chat.
    Users join a room based on the ticket ID.
    """

    async def connect(self):
        self.ticket_id = self.scope['url_route']['kwargs']['ticket_id']
        self.room_group_name = f'helpdesk_{self.ticket_id}'

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

        await self.send(text_data=json.dumps({
            'type': 'system',
            'message': f'Connected to Ticket #{self.ticket_id} chat.'
        }))

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        """Receive message from WebSocket, persist it, and broadcast to room."""
        data = json.loads(text_data)
        message = data.get('message', '').strip()
        if not message:
            return

        scope_user = self.scope.get('user')
        if scope_user and scope_user.is_authenticated:
            username = scope_user.username
        else:
            username = data.get('username', 'Anonymous')

        recipient_id = await self.save_message_and_notify(username, message)

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'username': username,
                'timestamp': datetime.now().strftime('%H:%M:%S')
            }
        )

        if recipient_id is not None:
            await self.channel_layer.group_send(
                f'notifications_{recipient_id}',
                {
                    'type': 'send_notification',
                    'message': f'New chat message on Ticket #{self.ticket_id} from {username}',
                    'timestamp': datetime.now().strftime('%H:%M:%S'),
                }
            )

    async def chat_message(self, event):
        """Receive message from room group and send to WebSocket."""
        await self.send(text_data=json.dumps({
            'type': 'chat',
            'message': event['message'],
            'username': event['username'],
            'timestamp': event['timestamp']
        }))

    @database_sync_to_async
    def save_message_and_notify(self, username, content):
        """Persist message and create a notification for the ticket owner if needed."""
        from django.contrib.auth.models import User
        from .models import Ticket, Message, Notification

        try:
            user = User.objects.get(username=username)
            ticket = Ticket.objects.select_related('created_by').get(id=self.ticket_id)
            Message.objects.create(
                ticket=ticket,
                sender=user,
                content=content
            )
            if ticket.created_by != user:
                Notification.objects.create(
                    user=ticket.created_by,
                    message=f'New chat message on Ticket #{ticket.id} from {user.username}'
                )
                return ticket.created_by.id
        except (User.DoesNotExist, Ticket.DoesNotExist):
            pass
        return None


class NotificationConsumer(AsyncWebsocketConsumer):
    """WebSocket consumer for real-time notifications."""

    async def connect(self):
        self.user = self.scope['user']
        if self.user.is_anonymous:
            await self.close()
            return

        self.group_name = f'notifications_{self.user.id}'
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        if hasattr(self, 'group_name'):
            await self.channel_layer.group_discard(
                self.group_name,
                self.channel_name
            )

    async def send_notification(self, event):
        """Send notification to WebSocket."""
        await self.send(text_data=json.dumps({
            'type': 'notification',
            'message': event['message'],
            'timestamp': event.get('timestamp', '')
        }))
