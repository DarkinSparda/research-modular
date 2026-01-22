from django.db import models
from apps.users.models import User


class Board(models.Model):
    title = models.CharField(max_length=200)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='owned_boards')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'boards'

    def __str__(self):
        return self.title


class BoardMember(models.Model):
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='members')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='board_memberships')
    role = models.CharField(max_length=20, default='member')  # 'admin' or 'member'

    class Meta:
        db_table = 'board_members'
        unique_together = ['board', 'user']

    def __str__(self):
        return f"{self.user.email} - {self.board.title} ({self.role})"


class List(models.Model):
    title = models.CharField(max_length=200)
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='lists')
    position = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'lists'
        ordering = ['position']

    def __str__(self):
        return self.title
