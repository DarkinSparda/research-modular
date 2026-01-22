from ninja import Schema
from datetime import datetime, date
from typing import Optional, Literal


class TaskIn(Schema):
    title: str
    description: Optional[str] = None
    priority: Optional[Literal['low', 'medium', 'high']] = None


class TaskUpdateIn(Schema):
    title: Optional[str] = None
    description: Optional[str] = None
    assignee_id: Optional[int] = None
    due_date: Optional[str] = None
    priority: Optional[Literal['low', 'medium', 'high']] = None


class TaskMoveIn(Schema):
    list_id: int
    position: int


class TaskOut(Schema):
    id: int
    title: str
    description: Optional[str] = None
    position: int
    list_id: int
    assignee_id: Optional[int] = None
    due_date: Optional[str] = None
    priority: str
    created_at: datetime
