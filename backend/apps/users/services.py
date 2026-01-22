from ninja.errors import HttpError
from .models import User
from .schemas import RegisterIn, LoginIn
from core.auth import create_token


class UserService:
    @staticmethod
    def register(data: RegisterIn) -> tuple:
        """Register a new user and return user + token"""
        if User.objects.filter(email=data.email).exists():
            raise HttpError(400, "Email already registered")

        user = User(
            email=data.email,
            name=data.name
        )
        user.set_password(data.password)
        user.save()

        token = create_token(user.id)
        return user, token

    @staticmethod
    def login(data: LoginIn) -> tuple:
        """Authenticate user and return user + token"""
        try:
            user = User.objects.get(email=data.email)
        except User.DoesNotExist:
            raise HttpError(401, "Invalid credentials")

        if not user.check_password(data.password):
            raise HttpError(401, "Invalid credentials")

        token = create_token(user.id)
        return user, token

    @staticmethod
    def get_user_by_email(email: str) -> User:
        """Get user by email"""
        try:
            return User.objects.get(email=email)
        except User.DoesNotExist:
            raise HttpError(404, "User not found")
