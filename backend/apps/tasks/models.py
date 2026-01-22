from django.db import models
from apps.users.models import User
from apps.boards.models import List


class Task(models.Model):
    title = models.CharField(max_length=500)
    description = models.TextField(null=True, blank=True)
    list = models.ForeignKey(List, on_delete=models.CASCADE, related_name='tasks')
    position = models.IntegerField(default=0)
    assignee = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_tasks')
    due_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tasks'
        ordering = ['position']

    def __str__(self):
        return self.title
