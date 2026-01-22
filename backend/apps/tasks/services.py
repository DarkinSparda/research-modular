from ninja.errors import HttpError
from django.db.models import Max, F
from datetime import datetime
from .models import Task
from .schemas import TaskIn, TaskUpdateIn, TaskMoveIn
from apps.boards.models import List
from apps.boards.services import ActivityService
from apps.boards.permissions import check_board_member


class TaskService:
    @staticmethod
    def create_task(list_id: int, data: TaskIn, user) -> Task:
        """Create a new task in a list"""
        try:
            lst = List.objects.get(id=list_id)
        except List.DoesNotExist:
            raise HttpError(404, "List not found")

        check_board_member(user, lst.board_id)

        max_pos = Task.objects.filter(list_id=list_id).aggregate(max=Max('position'))['max']
        new_position = (max_pos or -1) + 1

        task = Task.objects.create(
            title=data.title,
            description=data.description,
            list_id=list_id,
            position=new_position
        )
        ActivityService.log_task_activity(
            board_id=lst.board_id,
            user=user,
            action='task_created',
            task_id=task.id,
            details=task.title
        )
        return task

    @staticmethod
    def get_task(task_id: int, user) -> Task:
        """Get a single task"""
        try:
            task = Task.objects.select_related('list').get(id=task_id)
        except Task.DoesNotExist:
            raise HttpError(404, "Task not found")

        check_board_member(user, task.list.board_id)
        return task

    @staticmethod
    def update_task(task_id: int, data: TaskUpdateIn, user) -> Task:
        """Update task fields"""
        try:
            task = Task.objects.select_related('list').get(id=task_id)
        except Task.DoesNotExist:
            raise HttpError(404, "Task not found")

        check_board_member(user, task.list.board_id)

        if data.title is not None:
            task.title = data.title
        if data.description is not None:
            task.description = data.description
        if data.assignee_id is not None:
            task.assignee_id = data.assignee_id if data.assignee_id != 0 else None
        if data.due_date is not None:
            if data.due_date == '':
                task.due_date = None
            else:
                try:
                    task.due_date = datetime.strptime(data.due_date, '%Y-%m-%d').date()
                except ValueError:
                    raise HttpError(400, "Invalid date format. Use YYYY-MM-DD")

        task.save()
        ActivityService.log_task_activity(
            board_id=task.list.board_id,
            user=user,
            action='task_updated',
            task_id=task.id,
            details=task.title
        )
        return task

    @staticmethod
    def delete_task(task_id: int, user) -> None:
        """Delete a task"""
        try:
            task = Task.objects.select_related('list').get(id=task_id)
        except Task.DoesNotExist:
            raise HttpError(404, "Task not found")

        check_board_member(user, task.list.board_id)
        ActivityService.log_task_activity(
            board_id=task.list.board_id,
            user=user,
            action='task_deleted',
            task_id=task.id,
            details=task.title
        )
        task.delete()

    @staticmethod
    def move_task(task_id: int, data: TaskMoveIn, user) -> Task:
        """Move task to different list and/or position"""
        try:
            task = Task.objects.select_related('list').get(id=task_id)
        except Task.DoesNotExist:
            raise HttpError(404, "Task not found")

        check_board_member(user, task.list.board_id)

        try:
            new_list = List.objects.get(id=data.list_id)
        except List.DoesNotExist:
            raise HttpError(404, "Target list not found")

        check_board_member(user, new_list.board_id)

        old_list_id = task.list_id
        old_position = task.position
        new_position = data.position

        if old_list_id == data.list_id:
            if old_position < new_position:
                Task.objects.filter(
                    list_id=old_list_id,
                    position__gt=old_position,
                    position__lte=new_position
                ).update(position=F('position') - 1)
            elif old_position > new_position:
                Task.objects.filter(
                    list_id=old_list_id,
                    position__gte=new_position,
                    position__lt=old_position
                ).update(position=F('position') + 1)
        else:
            Task.objects.filter(
                list_id=old_list_id,
                position__gt=old_position
            ).update(position=F('position') - 1)

            Task.objects.filter(
                list_id=data.list_id,
                position__gte=new_position
            ).update(position=F('position') + 1)

        task.list_id = data.list_id
        task.position = new_position
        task.save()
        ActivityService.log_task_activity(
            board_id=new_list.board_id,
            user=user,
            action='task_moved',
            task_id=task.id,
            details=task.title
        )

        return task
