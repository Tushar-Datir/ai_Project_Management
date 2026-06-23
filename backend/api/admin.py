from fastapi import APIRouter, Depends

from dependencies.roles import require_role
from utils.roles import UserRole

router = APIRouter(
    prefix="/api/v1/admin",
    tags=["Admin"]
)


@router.get("/dashboard")
def dashboard(
    current_user=Depends(
        require_role(
            UserRole.SUPER_ADMIN
        )
    )
):

    return {
        "message": "Welcome Super Admin"
    }