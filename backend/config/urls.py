from django.contrib import admin
from django.urls import path
from ninja import NinjaAPI
from apps.users.api import router as auth_router
from apps.boards.api import router as boards_router
from apps.tasks.api import router as tasks_router

api = NinjaAPI(
    title="TaskBoard API",
    description="Modular Kanban Task Manager API",
    version="1.0.0"
)

api.add_router("/auth", auth_router)
api.add_router("/boards", boards_router)
api.add_router("", tasks_router)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
]
