# apps/notifications/urls.py
from django.urls import path
from .views import NotificationListView, mark_read_bulk, NotificationDetailView, unread_count

urlpatterns = [
    path('', NotificationListView.as_view(), name='notifications-list'),
    path('mark-read/', mark_read_bulk, name='notifications-mark-read'),
    path('<int:pk>/', NotificationDetailView.as_view(), name='notifications-detail'),
    path('unread-count/', unread_count, name='notifications-unread-count'),
]
