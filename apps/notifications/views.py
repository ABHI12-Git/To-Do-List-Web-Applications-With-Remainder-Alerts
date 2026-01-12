# apps/notifications/views.py
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
from .models import Notification
from .serializers import NotificationSerializer, NotificationUpdateSerializer

class NotificationListView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def mark_read_bulk(request):
    ids = request.data.get('ids', [])
    qs = Notification.objects.filter(user=request.user, id__in=ids)
    count = qs.update(is_read=True)
    return Response({'marked_read': count}, status=status.HTTP_200_OK)

class NotificationDetailView(generics.UpdateAPIView, generics.RetrieveAPIView):
    serializer_class = NotificationUpdateSerializer
    permission_classes = [IsAuthenticated]
    queryset = Notification.objects.all()

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def unread_count(request):
    count = Notification.objects.filter(user=request.user, is_read=False).count()
    return Response({'unread': count}, status=status.HTTP_200_OK)
