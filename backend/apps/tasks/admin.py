from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'list', 'position', 'assignee', 'due_date', 'created_at')
    list_filter = ('list__board', 'due_date', 'created_at')
    search_fields = ('title', 'description', 'assignee__email')
    ordering = ('list', 'position')
