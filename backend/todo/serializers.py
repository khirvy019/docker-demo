from rest_framework import serializers

from .models import TodoList, TodoItem


class TodoListSerializer(serializers.ModelSerializer):
    item_count = serializers.SerializerMethodField()
    completed_count = serializers.SerializerMethodField()

    class Meta:
        model = TodoList
        fields = ["id", "name", "created_at", "item_count", "completed_count"]
        read_only_fields = ["created_at"]

    def get_item_count(self, obj):
        return obj.items.count()

    def get_completed_count(self, obj):
        return obj.items.filter(done=True).count()


class TodoItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = TodoItem
        fields = "__all__"
