from ninja import Schema
from datetime import datetime
from typing import Optional, List as ListType


class BoardIn(Schema):
    title: str


class OwnerOut(Schema):
    id: int
    name: str


class BoardOut(Schema):
    id: int
    title: str
    owner: OwnerOut
    created_at: datetime


class MemberUserOut(Schema):
    id: int
    email: str
    name: str


class MemberOut(Schema):
    id: int
    user: MemberUserOut
    role: str


class AddMemberIn(Schema):
    email: str
    role: str = 'member'


class ListIn(Schema):
    title: str


class ListOut(Schema):
    id: int
    title: str
    position: int


class TaskOutBrief(Schema):
    id: int
    title: str
    description: Optional[str] = None
    position: int
    assignee_id: Optional[int] = None
    due_date: Optional[str] = None


class ListWithTasksOut(Schema):
    id: int
    title: str
    position: int
    tasks: ListType[TaskOutBrief]


class BoardDetailOut(Schema):
    id: int
    title: str
    owner: OwnerOut
    members: ListType[MemberOut]
    lists: ListType[ListWithTasksOut]


class ActivityUserOut(Schema):
    id: int
    name: str


class ActivityLogOut(Schema):
    id: int
    action: str
    task_id: Optional[int] = None
    details: Optional[str] = None
    created_at: datetime
    user: ActivityUserOut
