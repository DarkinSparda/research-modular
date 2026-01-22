from ninja import Router
from typing import List as ListType
from .schemas import (
    BoardIn, BoardOut, BoardDetailOut,
    AddMemberIn, MemberOut,
    ListIn, ListOut,
    ActivityLogOut
)
from .services import BoardService, ListService, ActivityService
from core.auth import AuthBearer

router = Router(tags=['Boards'])
auth = AuthBearer()


@router.get("/", response=ListType[BoardOut], auth=auth)
def list_boards(request):
    """List all boards where user is a member"""
    boards = BoardService.get_user_boards(request.auth)
    return [
        {
            "id": b.id,
            "title": b.title,
            "owner": {"id": b.owner.id, "name": b.owner.name},
            "created_at": b.created_at
        }
        for b in boards
    ]


@router.post("/", response=BoardOut, auth=auth)
def create_board(request, data: BoardIn):
    """Create a new board"""
    board = BoardService.create_board(data, request.auth)
    return {
        "id": board.id,
        "title": board.title,
        "owner": {"id": board.owner.id, "name": board.owner.name},
        "created_at": board.created_at
    }


@router.get("/{board_id}", response=BoardDetailOut, auth=auth)
def get_board(request, board_id: int):
    """Get board with all lists and tasks"""
    return BoardService.get_board_detail(board_id, request.auth)


@router.put("/{board_id}", response=BoardOut, auth=auth)
def update_board(request, board_id: int, data: BoardIn):
    """Update board title (admin only)"""
    board = BoardService.update_board(board_id, data, request.auth)
    return {
        "id": board.id,
        "title": board.title,
        "owner": {"id": board.owner.id, "name": board.owner.name},
        "created_at": board.created_at
    }


@router.delete("/{board_id}", auth=auth)
def delete_board(request, board_id: int):
    """Delete board (owner only)"""
    BoardService.delete_board(board_id, request.auth)
    return {"success": True}


@router.post("/{board_id}/members", response=MemberOut, auth=auth)
def add_member(request, board_id: int, data: AddMemberIn):
    """Add member to board (admin only)"""
    member = BoardService.add_member(board_id, data.email, data.role, request.auth)
    return {
        "id": member.id,
        "user": {
            "id": member.user.id,
            "email": member.user.email,
            "name": member.user.name
        },
        "role": member.role
    }


@router.delete("/{board_id}/members/{user_id}", auth=auth)
def remove_member(request, board_id: int, user_id: int):
    """Remove member from board (admin only, cannot remove owner)"""
    BoardService.remove_member(board_id, user_id, request.auth)
    return {"success": True}


# List endpoints
@router.post("/{board_id}/lists", response=ListOut, auth=auth)
def create_list(request, board_id: int, data: ListIn):
    """Create a new list in a board"""
    lst = ListService.create_list(board_id, data, request.auth)
    return {"id": lst.id, "title": lst.title, "position": lst.position}


@router.put("/lists/{list_id}", response=ListOut, auth=auth)
def update_list(request, list_id: int, data: ListIn):
    """Update list title"""
    lst = ListService.update_list(list_id, data, request.auth)
    return {"id": lst.id, "title": lst.title, "position": lst.position}


@router.delete("/lists/{list_id}", auth=auth)
def delete_list(request, list_id: int):
    """Delete list and all its tasks"""
    ListService.delete_list(list_id, request.auth)
    return {"success": True}


@router.get("/{board_id}/activity", response=ListType[ActivityLogOut], auth=auth)
def get_activity(request, board_id: int):
    """Get recent activity for a board"""
    logs = ActivityService.get_recent_activity(board_id, request.auth, limit=50)
    return [
        {
            "id": log.id,
            "action": log.action,
            "task_id": log.task_id,
            "details": log.details,
            "created_at": log.created_at,
            "user": {"id": log.user.id, "name": log.user.name}
        }
        for log in logs
    ]
