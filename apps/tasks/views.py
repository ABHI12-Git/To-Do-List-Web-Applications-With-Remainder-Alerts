# # apps/tasks/views.py
# from rest_framework import viewsets, status
# from rest_framework.decorators import action
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated
# from django_filters.rest_framework import DjangoFilterBackend
# from rest_framework.filters import SearchFilter, OrderingFilter

# from .models import Task
# from .serializers import TaskSerializer, TaskDetailSerializer
# from .filters import TaskFilter
# from .services import toggle_complete
# from apps.common.mixins import OwnerQuerySetMixin

# class TaskViewSet(OwnerQuerySetMixin, viewsets.ModelViewSet):
#     permission_classes = [IsAuthenticated]
#     serializer_class = TaskSerializer
#     queryset = Task.objects.all()
#     filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
#     filterset_class = TaskFilter
#     search_fields = ['title', 'description']
#     ordering_fields = ['due_date', 'created_at', 'priority']

#     def get_serializer_class(self):
#         if self.action in ['retrieve', 'update', 'partial_update']:
#             return TaskDetailSerializer
#         return TaskSerializer

#     @action(detail=True, methods=['post'], url_path='toggle-complete')
#     def toggle_complete_action(self, request, pk=None):
#         task = self.get_object()
#         task = toggle_complete(task)
#         return Response(TaskDetailSerializer(task).data, status=status.HTTP_200_OK)


# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated
# from rest_framework import status

# from .models import Task
# from .serializers import TaskSerializer
# class TaskListCreateAPIView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         tasks = Task.objects.filter(owner=request.user)
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = TaskSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(owner=request.user)   # ✅ FIXED
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# # -------------------------
# # RETRIEVE + UPDATE + DELETE
# # -------------------------
# class TaskDetailAPIView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get_object(self, pk, user):
#         return Task.objects.get(pk=pk, owner=user)   # ✅ FIXED

#     def get(self, request, pk):
#         task = self.get_object(pk, request.user)
#         serializer = TaskSerializer(task)
#         return Response(serializer.data)

#     def put(self, request, pk):
#         task = self.get_object(pk, request.user)
#         serializer = TaskSerializer(task, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def delete(self, request, pk):
#         task = self.get_object(pk, request.user)
#         task.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    

# class CategoryListView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         categories = ["Work", "Personal", "Shopping"]  # example data
#         return Response(categories)

# class TaskListView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         tasks = ["Task 1", "Task 2"]  # example data



# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated
# from rest_framework import status

# from .models import Task
# from .serializers import TaskSerializer

# # -------------------------
# # TASK LIST + CREATE
# # -------------------------
# class TaskListCreateAPIView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         tasks = Task.objects.filter(owner=request.user)
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = TaskSerializer(data=request.data,context={'request': request})
#         if serializer.is_valid():
#             serializer.save(owner=request.user)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# # -------------------------
# # TASK RETRIEVE + UPDATE + DELETE
# # -------------------------
# class TaskDetailAPIView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get_object(self, pk, user):
#         return Task.objects.get(pk=pk, owner=user)

#     def get(self, request, pk):
#         task = self.get_object(pk, request.user)
#         serializer = TaskSerializer(task)
#         return Response(serializer.data)

#     def put(self, request, pk):
#         task = self.get_object(pk, request.user)
#         serializer = TaskSerializer(task, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def delete(self, request, pk):
#         task = self.get_object(pk, request.user)
#         task.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


# # -------------------------
# # CATEGORIES
# # -------------------------
# class CategoryListView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         categories = ["Work", "Personal", "Shopping"]  # example data
#         return Response(categories)


# # -------------------------
# # SIMPLE TASK LIST (example)
# # -------------------------
# class TaskListView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         tasks = ["Task 1", "Task 2"]  # example data
#         # return Response(tasks)
#         return Response(tasks)





# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated
# from rest_framework import status

# from .models import Task, Category
# from .serializers import TaskSerializer, CategorySerializer

# class TaskListCreateAPIView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         tasks = Task.objects.filter(owner=request.user)
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = TaskSerializer(data=request.data, context={'request': request})
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class CategoryListView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         categories = Category.objects.filter(owner=request.user)
#         serializer = CategorySerializer(categories, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = CategorySerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(owner=request.user)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import Task, Category
from .serializers import TaskSerializer, CategorySerializer

# -----------------------------
# TASK LIST / CREATE
# -----------------------------
class TaskListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tasks = Task.objects.filter(owner=request.user)
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TaskSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# -----------------------------
# TASK DETAIL / UPDATE / DELETE
# -----------------------------
class TaskDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        return Task.objects.get(pk=pk, owner=user)

    def get(self, request, pk):
        task = self.get_object(pk, request.user)
        serializer = TaskSerializer(task)
        return Response(serializer.data)

    def put(self, request, pk):
        task = self.get_object(pk, request.user)
        serializer = TaskSerializer(task, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        task = self.get_object(pk, request.user)
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# -----------------------------
# CATEGORY LIST / CREATE
# -----------------------------
class CategoryListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        categories = Category.objects.filter(owner=request.user)
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
