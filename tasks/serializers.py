from rest_framework import serializers
from .models import Task
from django.utils import timezone

class TaskSerializer(serializers.ModelSerializer):
    is_overdue = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = ["id", "title", "desc", "due_date", "priority", "is_completed", "created_at", "is_overdue"]

    def get_is_overdue(self, obj):
        if obj.due_date and not obj.is_completed:
            return obj.due_date < timezone.now().date()
        return False

