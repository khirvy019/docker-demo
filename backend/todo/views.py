from rest_framework import viewsets
from django_filters import rest_framework as filters

from .models import TodoList, TodoItem
from .filters import TodoItemFilter
from .serializers import TodoListSerializer, TodoItemSerializer

# Create your views here.
class TodoListViewSet(viewsets.ModelViewSet):
    serializer_class = TodoListSerializer

    def get_queryset(self):
        return TodoList.objects.all()


class TodoItemViewSet(viewsets.ModelViewSet):
    serializer_class = TodoItemSerializer

    filter_backends = (filters.DjangoFilterBackend,)
    filterset_class = TodoItemFilter

    def get_queryset(self):
        return TodoItem.objects.all()
