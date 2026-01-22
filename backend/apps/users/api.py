from ninja import Router
from .schemas import RegisterIn, LoginIn, UserOut, AuthResponse
from .services import UserService
from core.auth import AuthBearer

router = Router(tags=['Auth'])


@router.post("/register", response=AuthResponse)
def register(request, data: RegisterIn):
    """Register a new user"""
    user, token = UserService.register(data)
    return {
        "user": {"id": user.id, "email": user.email, "name": user.name},
        "token": token
    }


@router.post("/login", response=AuthResponse)
def login(request, data: LoginIn):
    """Login user"""
    user, token = UserService.login(data)
    return {
        "user": {"id": user.id, "email": user.email, "name": user.name},
        "token": token
    }


@router.get("/me", response=UserOut, auth=AuthBearer())
def get_current_user(request):
    """Get current authenticated user"""
    user = request.auth
    return {"id": user.id, "email": user.email, "name": user.name}
