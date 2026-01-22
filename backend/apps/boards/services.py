from ninja.errors import HttpError
from django.db.models import Max
from .models import Board, BoardMember, List, ActivityLog
from .schemas import BoardIn, ListIn
from .permissions import check_board_member, check_board_admin, check_board_owner
from apps.users.models import User


class BoardService:
    @staticmethod
    def get_user_boards(user) -> list:
        """Get all boards where user is a member"""
        board_ids = BoardMember.objects.filter(user=user).values_list('board_id', flat=True)
        return Board.objects.filter(id__in=board_ids).select_related('owner')

    @staticmethod
    def create_board(data: BoardIn, user) -> Board:
        """Create a new board with user as owner and admin"""
        board = Board.objects.create(
            title=data.title,
            owner=user
        )
        BoardMember.objects.create(
            board=board,
            user=user,
            role='admin'
        )
        return board

    @staticmethod
    def get_board_detail(board_id: int, user) -> dict:
        """Get full board details with members, lists, and tasks"""
        check_board_member(user, board_id)

        try:
            board = Board.objects.select_related('owner').get(id=board_id)
        except Board.DoesNotExist:
            raise HttpError(404, "Board not found")

        members = BoardMember.objects.filter(board=board).select_related('user')
        lists = List.objects.filter(board=board).prefetch_related('tasks')

        return {
            "id": board.id,
            "title": board.title,
            "owner": {"id": board.owner.id, "name": board.owner.name},
            "members": [
                {
                    "id": m.id,
                    "user": {"id": m.user.id, "email": m.user.email, "name": m.user.name},
                    "role": m.role
                }
                for m in members
            ],
            "lists": [
                {
                    "id": lst.id,
                    "title": lst.title,
                    "position": lst.position,
                    "tasks": [
                        {
                            "id": t.id,
                            "title": t.title,
                            "description": t.description,
                            "position": t.position,
                            "assignee_id": t.assignee_id,
                            "due_date": str(t.due_date) if t.due_date else None
                        }
                        for t in lst.tasks.all()
                    ]
                }
                for lst in lists
            ]
        }

    @staticmethod
    def update_board(board_id: int, data: BoardIn, user) -> Board:
        """Update board title (admin only)"""
        check_board_admin(user, board_id)

        try:
            board = Board.objects.get(id=board_id)
        except Board.DoesNotExist:
            raise HttpError(404, "Board not found")

        board.title = data.title
        board.save()
        return board

    @staticmethod
    def delete_board(board_id: int, user) -> None:
        """Delete board (owner only)"""
        check_board_owner(user, board_id)

        try:
            board = Board.objects.get(id=board_id)
        except Board.DoesNotExist:
            raise HttpError(404, "Board not found")

        board.delete()

    @staticmethod
    def add_member(board_id: int, email: str, role: str, user) -> BoardMember:
        """Add a member to the board (admin only)"""
        check_board_admin(user, board_id)

        try:
            new_user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise HttpError(404, "User not found")

        if BoardMember.objects.filter(board_id=board_id, user=new_user).exists():
            raise HttpError(400, "User is already a member")

        member = BoardMember.objects.create(
            board_id=board_id,
            user=new_user,
            role=role
        )
        return member

    @staticmethod
    def remove_member(board_id: int, user_id: int, user) -> None:
        """Remove a member from the board (admin only, cannot remove owner)"""
        check_board_admin(user, board_id)

        try:
            board = Board.objects.get(id=board_id)
        except Board.DoesNotExist:
            raise HttpError(404, "Board not found")

        if board.owner_id == user_id:
            raise HttpError(400, "Cannot remove the board owner")

        member = BoardMember.objects.filter(board_id=board_id, user_id=user_id).first()
        if not member:
            raise HttpError(404, "Member not found")

        member.delete()


class ListService:
    @staticmethod
    def create_list(board_id: int, data: ListIn, user) -> List:
        """Create a new list in a board"""
        check_board_member(user, board_id)

        try:
            board = Board.objects.get(id=board_id)
        except Board.DoesNotExist:
            raise HttpError(404, "Board not found")

        max_pos = List.objects.filter(board_id=board_id).aggregate(max=Max('position'))['max']
        new_position = (max_pos or -1) + 1

        lst = List.objects.create(
            title=data.title,
            board=board,
            position=new_position
        )
        return lst

    @staticmethod
    def update_list(list_id: int, data: ListIn, user) -> List:
        """Update list title"""
        try:
            lst = List.objects.get(id=list_id)
        except List.DoesNotExist:
            raise HttpError(404, "List not found")

        check_board_member(user, lst.board_id)

        lst.title = data.title
        lst.save()
        return lst

    @staticmethod
    def delete_list(list_id: int, user) -> None:
        """Delete list and all its tasks"""
        try:
            lst = List.objects.get(id=list_id)
        except List.DoesNotExist:
            raise HttpError(404, "List not found")

        check_board_member(user, lst.board_id)

        lst.delete()


class ActivityService:
    @staticmethod
    def log_task_activity(board_id: int, user, action: str, task_id=None, details=None) -> ActivityLog:
        return ActivityLog.objects.create(
            board_id=board_id,
            user=user,
            action=action,
            task_id=task_id,
            details=details
        )

    @staticmethod
    def get_recent_activity(board_id: int, user, limit: int = 50) -> list:
        check_board_member(user, board_id)
        return ActivityLog.objects.filter(board_id=board_id).select_related('user')[:limit]
