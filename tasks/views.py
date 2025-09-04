from rest_framework import filters, viewsets
from django.utils import timezone
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    filter_backends = [filters.OrderingFilter, filters.SearchFilter]
    ordering_fields = ["created_at", "priority", "due_date"]
    search_fields = ["title", "desc"]

    def get_queryset(self):
        tasks = Task.objects.all().order_by("-created_at")
        request = self.request

        is_completed = request.query_params.get("is_completed")
        if is_completed:
            tasks = tasks.filter(is_completed=is_completed.lower() == "true")

        priority = request.query_params.get("priority")
        if priority:
            tasks = tasks.filter(priority=priority.lower())

        overdue = request.query_params.get("overdue")
        if overdue and overdue.lower() == "true":
            today = timezone.now().date()
            tasks = tasks.filter(due_date__lt=today, is_completed=False)

        return tasks
