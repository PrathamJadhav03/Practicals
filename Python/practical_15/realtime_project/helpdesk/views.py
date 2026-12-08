from django.contrib.auth.models import User
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Ticket, Message, Notification
from .notifications import create_and_push_notification
from .serializers import (
    UserSerializer, UserRegistrationSerializer,
    TicketSerializer, TicketListSerializer,
    MessageSerializer, NotificationSerializer
)


class UserViewSet(viewsets.ModelViewSet):
    """
    REST API for Users.
    Allows registration via POST /api/users/ and authenticated listing/profile lookup.
    """
    queryset = User.objects.all().order_by('id')

    def get_serializer_class(self):
        if self.action == 'create':
            return UserRegistrationSerializer
        return UserSerializer

    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]
        return [IsAuthenticated()]

    @action(detail=False, methods=['get'])
    def me(self, request):
        """Return currently authenticated user's profile."""
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


class TicketViewSet(viewsets.ModelViewSet):
    """
    REST API for Tickets.
    Provides list, create, retrieve, update, delete operations.
    """
    queryset = Ticket.objects.select_related('created_by').prefetch_related('messages__sender')
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'list':
            return TicketListSerializer
        return TicketSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=['post'])
    def add_message(self, request, pk=None):
        """Add a message to a ticket and notify the ticket creator."""
        ticket = self.get_object()
        content = request.data.get('content', '').strip()

        if not content:
            return Response(
                {'error': 'Message content is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        message = Message.objects.create(
            ticket=ticket,
            sender=request.user,
            content=content
        )

        if ticket.created_by != request.user:
            create_and_push_notification(
                ticket.created_by,
                f"New reply on Ticket #{ticket.id} from {request.user.username}"
            )

        serializer = MessageSerializer(message)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class MessageViewSet(viewsets.ModelViewSet):
    """REST API for Messages."""
    queryset = Message.objects.select_related('sender', 'ticket')
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        message = serializer.save(sender=self.request.user)
        ticket = message.ticket
        if ticket.created_by != self.request.user:
            create_and_push_notification(
                ticket.created_by,
                f"New message on Ticket #{ticket.id} from {self.request.user.username}"
            )


class NotificationViewSet(viewsets.ModelViewSet):
    """REST API for Notifications."""
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = Notification.objects.select_related('user').filter(user=self.request.user)
        if self.request.query_params.get('unread') == 'true':
            qs = qs.filter(is_read=False)
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['post'])
    def mark_all_read(self, request):
        """Mark all notifications as read."""
        updated = Notification.objects.filter(
            user=request.user, is_read=False
        ).update(is_read=True)

        return Response({'status': 'All notifications marked as read.', 'updated': updated})
