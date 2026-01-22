from ninja import Schema
from datetime import datetime, date
from typing import Optional


class TaskIn(Schema):
    title: str
    description: Optional[str] = None


class TaskUpdateIn(Schema):
    title: Optional[str] = None
    description: Optional[str] = None
    assignee_id: Optional[int] = None
    due_date: Optional[str] = None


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
    created_at: datetime
