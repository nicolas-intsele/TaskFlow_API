import django_filters

from .models import Task


class TaskFilter(django_filters.FilterSet):
    status = django_filters.CharFilter(field_name="status", lookup_expr="exact")
    priority = django_filters.CharFilter(field_name="priority", lookup_expr="exact")
    assignee = django_filters.NumberFilter(field_name="assignee_id", lookup_expr="exact")
    
    class Meta:
        model = Task
        fields = ["status", "priority", "assignee"]