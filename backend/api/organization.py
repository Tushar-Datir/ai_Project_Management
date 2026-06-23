from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from core.database import get_db

from schemas.organization import (
    OrganizationCreate
)

from services.organization_service import (
    create_organization_service,
    get_organization_service,
    get_all_organizations_service,
    delete_organization_service
)

from dependencies.roles import (
    require_role
)

from utils.roles import UserRole

router = APIRouter(
    prefix="/api/v1/organizations",
    tags=["Organizations"]
)


@router.post("/")
def create_organization(
    data: OrganizationCreate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_role(
            UserRole.SUPER_ADMIN,
            UserRole.ORG_ADMIN
        )
    )
):
    return create_organization_service(
        db,
        data,
        current_user.id
    )


@router.get("/")
def get_all_organizations(
    db: Session = Depends(get_db)
):
    return get_all_organizations_service(db)


@router.get("/{organization_id}")
def get_organization(
    organization_id: int,
    db: Session = Depends(get_db)
):
    organization = (
        get_organization_service(
            db,
            organization_id
        )
    )

    if not organization:
        raise HTTPException(
            status_code=404,
            detail="Organization not found"
        )

    return organization


@router.delete("/{organization_id}")
def delete_organization(
    organization_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_role(
            UserRole.SUPER_ADMIN
        )
    )
):
    deleted = (
        delete_organization_service(
            db,
            organization_id
        )
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Organization not found"
        )

    return {
        "message":
        "Organization deleted"
    }