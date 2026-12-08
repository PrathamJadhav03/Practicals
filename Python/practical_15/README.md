# Practical 15: Real-Time Django Application (REST API + WebSockets)

Live Help Desk system built with **Django**, **Django REST Framework (DRF)**, and **Django Channels (WebSockets)**.

## Features
- **REST APIs (`/api/`)**:
  - `/api/users/` — User listing, registration, and `/api/users/me/` profile endpoint
  - `/api/tickets/` — Ticket CRUD + `/api/tickets/<id>/add_message/` action
  - `/api/messages/` — Help-desk messages CRUD (auto-creates notifications)
  - `/api/notifications/` — User notifications + `/api/notifications/mark_all_read/` + `?unread=true` filter
- **Real-Time WebSockets (`/ws/`)**:
  - `ws/chat/<ticket_id>/` — Real-time ticket chat room (`ChatConsumer`)
  - `ws/notifications/` — Authenticated live notification stream (`NotificationConsumer`)
- **Testing**: `helpdesk/tests.py` covering REST endpoints, permissions, pagination, and notification triggers
- **Deployment & Performance Considerations**:
  - Query optimization (`select_related`, `prefetch_related`, database indexes on `status`, `created_at`, `timestamp`, `is_read`)
  - DRF pagination (`PageNumberPagination`) and rate throttling (`AnonRateThrottle`, `UserRateThrottle`)
  - ASGI server (`daphne`) with environment-driven Redis `CHANNEL_LAYERS` (`REDIS_URL`) for multi-worker scaling
  - Production security settings toggled via `DJANGO_DEBUG=False` and `DJANGO_SECRET_KEY`

## Setup & Run Instructions
```bash
pip install -r requirements.txt
cd realtime_project
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py test
python manage.py runserver
```

## Production Deployment Notes
1. Set environment variables:
   - `DJANGO_DEBUG=False`
   - `DJANGO_SECRET_KEY=<strong-random-key>`
   - `DJANGO_ALLOWED_HOSTS=yourdomain.com,localhost`
   - `REDIS_URL=redis://127.0.0.1:6379/0` (install `channels-redis`)
2. Collect static files: `python manage.py collectstatic`
3. Run with ASGI server: `daphne -b 0.0.0.0 -p 8000 realtime_project.asgi:application`
