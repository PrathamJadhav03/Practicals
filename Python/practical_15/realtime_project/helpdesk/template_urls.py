from django.urls import path
from django.shortcuts import render
from .models import Ticket, Message


def chat_view(request, ticket_id):
    history = Message.objects.select_related('sender').filter(ticket_id=ticket_id)
    return render(request, 'helpdesk/chat.html', {
        'ticket_id': ticket_id,
        'history': history,
        'username': request.user.username if request.user.is_authenticated else 'Guest'
    })


def home_view(request):
    tickets = Ticket.objects.select_related('created_by')[:10]
    return render(request, 'helpdesk/home.html', {
        'tickets': tickets,
    })


urlpatterns = [
    path('', home_view, name='home'),
    path('chat/<int:ticket_id>/', chat_view, name='chat'),
]
