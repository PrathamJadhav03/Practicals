from datetime import datetime
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from .models import Notification


def create_and_push_notification(recipient, message_text):
    """Persist a Notification and push it over Channels if a channel layer exists."""
    notification = Notification.objects.create(
        user=recipient,
        message=message_text,
    )
    channel_layer = get_channel_layer()
    if channel_layer is not None:
        async_to_sync(channel_layer.group_send)(
            f'notifications_{recipient.id}',
            {
                'type': 'send_notification',
                'message': notification.message,
                'timestamp': datetime.now().strftime('%H:%M:%S'),
            }
        )
    return notification
