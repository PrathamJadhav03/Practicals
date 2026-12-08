from django.contrib import admin
from .models import Ticket, Message, Notification

admin.site.register(Ticket)
admin.site.register(Message)
admin.site.register(Notification)
