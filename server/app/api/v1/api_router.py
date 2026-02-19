from fastapi import APIRouter
from app.api.v1.auth.router import router as auth_router
from app.api.v1.projects.router import router as projects_router
from app.api.v1.project_config.router import router as project_config_router
from app.api.v1.issues.router import router as issues_router
from app.api.v1.for_you.router import router as for_you_router
from app.api.v1.admin.router import router as admin_router
from app.api.v1.users.router import router as users_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["auth"])
api_router.include_router(projects_router, prefix="/projects", tags=["projects"])
api_router.include_router(project_config_router, prefix="/project-config", tags=["project-config"])
api_router.include_router(issues_router, prefix="/issues", tags=["issues"])
api_router.include_router(for_you_router, prefix="/for-you", tags=["for-you"])
api_router.include_router(admin_router, prefix="/admin", tags=["admin"])
api_router.include_router(users_router, prefix="/users", tags=["users"])
