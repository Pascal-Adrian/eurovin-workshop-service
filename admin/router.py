from fastapi import APIRouter, Depends

from auth.dependencies import require_admin
from admin.users_router import AdminUsersRouter

AdminRouter = APIRouter(
    prefix="/admin",
    dependencies=[Depends(require_admin)],
)

AdminRouter.include_router(AdminUsersRouter)
