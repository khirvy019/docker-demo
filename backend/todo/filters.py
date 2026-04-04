from django_filters import rest_framework as filters

class TodoItemFilter(filters.FilterSet):
    todo_list_id = filters.NumberFilter()
    done = filters.BooleanFilter()
