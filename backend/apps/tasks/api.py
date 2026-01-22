from ninja import Router
from .schemas import TaskIn, TaskUpdateIn, TaskMoveIn, TaskOut
from .services import TaskService
from core.auth import AuthBearer

router = Router(tags=['Tasks'])
auth = AuthBearer()


def format_task(task) -> dict:
    """Format task for response"""
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "position": task.position,
        "list_id": task.list_id,
        "assignee_id": task.assignee_id,
        "due_date": str(task.due_date) if task.due_date else None,
        "priority": task.priority,
        "created_at": task.created_at
    }


@router.post("/lists/{list_id}/tasks", response=TaskOut, auth=auth)
def create_task(request, list_id: int, data: TaskIn):
    """Create a new task in a list"""
    task = TaskService.create_task(list_id, data, request.auth)
    return format_task(task)


@router.get("/tasks/{task_id}", response=TaskOut, auth=auth)
def get_task(request, task_id: int):
    """Get a single task"""
    task = TaskService.get_task(task_id, request.auth)
    return format_task(task)


@router.put("/tasks/{task_id}", response=TaskOut, auth=auth)
def update_task(request, task_id: int, data: TaskUpdateIn):
    """Update a task"""
    task = TaskService.update_task(task_id, data, request.auth)
    return format_task(task)


@router.delete("/tasks/{task_id}", auth=auth)
def delete_task(request, task_id: int):
    """Delete a task"""
    TaskService.delete_task(task_id, request.auth)
    return {"success": True}


@router.put("/tasks/{task_id}/move", response=TaskOut, auth=auth)
def move_task(request, task_id: int, data: TaskMoveIn):
    """Move task to different list and/or position"""
    task = TaskService.move_task(task_id, data, request.auth)
    return format_task(task)
