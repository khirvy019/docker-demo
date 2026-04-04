from django.db import models

# Create your models here.
class TodoList(models.Model):
    name = models.CharField(max_length=75)
    created_at = models.DateTimeField(auto_now_add=True)


class TodoItem(models.Model):
    todo_list = models.ForeignKey(TodoList, on_delete=models.CASCADE, related_name="items")
    description = models.CharField(max_length=50)
    done = models.BooleanField(default=False)
