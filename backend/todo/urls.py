from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import TodoListViewSet, TodoItemViewSet

router = DefaultRouter()
router.register(r'lists', TodoListViewSet, basename='todo-list')
router.register(r'items', TodoItemViewSet, basename='todo-items')

urlpatterns = [
    path('', include(router.urls)),
]
