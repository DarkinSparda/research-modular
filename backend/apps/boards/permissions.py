from ninja.errors import HttpError
from .models import BoardMember, Board


def check_board_member(user, board_id: int) -> None:
    """Permission layer: Check if user is a member of the board"""
    if not BoardMember.objects.filter(board_id=board_id, user=user).exists():
        raise HttpError(403, "Not a board member")


def check_board_admin(user, board_id: int) -> None:
    """Check if user is admin of board"""
    member = BoardMember.objects.filter(board_id=board_id, user=user).first()
    if not member or member.role != 'admin':
        raise HttpError(403, "Admin access required")


def check_board_owner(user, board_id: int) -> None:
    """Check if user is owner of board"""
    board = Board.objects.filter(id=board_id).first()
    if not board:
        raise HttpError(404, "Board not found")
    if board.owner_id != user.id:
        raise HttpError(403, "Owner access required")


def get_member_role(user, board_id: int) -> str:
    """Get the user's role in a board, or None if not a member"""
    member = BoardMember.objects.filter(board_id=board_id, user=user).first()
    return member.role if member else None
