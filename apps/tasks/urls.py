# # apps/tasks/urls.py
# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import TaskViewSet

# router = DefaultRouter()
# router.register('', TaskViewSet, basename='task')

# urlpatterns = [
#     path('', include(router.urls)),
# ]
# from django.urls import path
# from .views import TaskListCreateAPIView, TaskDetailAPIView,views, CategoryListView

# urlpatterns = [
#     path("tasks/", TaskListCreateAPIView.as_view()),
#     path("tasks/<int:pk>/", TaskDetailAPIView.as_view()),
#     path('categories/', views.CategoryListView.as_view(), name='category-list'),
#     path('tasks/', views.TaskListView.as_view(), name='task-list'),
# ]


from django.urls import path
from .views import TaskListCreateAPIView, TaskDetailAPIView, CategoryListView

urlpatterns = [
    # Task CRUD
    path("tasks/", TaskListCreateAPIView.as_view(), name="task-list-create"),
    path("tasks/<int:pk>/", TaskDetailAPIView.as_view(), name="task-detail"),

    # Categories
    path("categories/", CategoryListView.as_view(), name="category-list"),

    # Optional: separate TaskListView if needed
    # path("tasks/all/", TaskListView.as_view(), name="task-list"),
]

