from django.shortcuts import render
from .models import Task
from .serializers import TaskSerializer
from rest_framework import filters, viewsets
from django.utils import timezone

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    filter_backends = [filters.OrderingFilter, filters.SearchFilter]
    ordering_fields = ["created_at", "priority", "due_date"]
    search_fields = ["title", "description"]

    def get_queryset(self):
        queryset = super().get_queryset()
        overdue = self.request.query_params.get("overdue")
        if overdue == "true":
            today = timezone.now().date()
            queryset = queryset.filter(due_date__lt=today, is_completed=False)
        return queryset

