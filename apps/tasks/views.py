# apps/tasks/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Task
from .serializers import TaskSerializer, TaskDetailSerializer
from .filters import TaskFilter
from .services import toggle_complete
from apps.common.mixins import OwnerQuerySetMixin

class TaskViewSet(OwnerQuerySetMixin, viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = TaskSerializer
    queryset = Task.objects.all()
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = TaskFilter
    search_fields = ['title', 'description']
    ordering_fields = ['due_date', 'created_at', 'priority']

    def get_serializer_class(self):
        if self.action in ['retrieve', 'update', 'partial_update']:
            return TaskDetailSerializer
        return TaskSerializer

    @action(detail=True, methods=['post'], url_path='toggle-complete')
    def toggle_complete_action(self, request, pk=None):
        task = self.get_object()
        task = toggle_complete(task)
        return Response(TaskDetailSerializer(task).data, status=status.HTTP_200_OK)
