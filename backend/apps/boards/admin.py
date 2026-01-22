from django.contrib import admin
from .models import Board, BoardMember, List


@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'owner', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'owner__email')
    ordering = ('-created_at',)


@admin.register(BoardMember)
class BoardMemberAdmin(admin.ModelAdmin):
    list_display = ('id', 'board', 'user', 'role')
    list_filter = ('role',)
    search_fields = ('board__title', 'user__email')


@admin.register(List)
class ListAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'board', 'position', 'created_at')
    list_filter = ('board', 'created_at')
    search_fields = ('title', 'board__title')
    ordering = ('board', 'position')
