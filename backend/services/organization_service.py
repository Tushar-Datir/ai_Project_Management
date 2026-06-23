from sqlalchemy.orm import Session

from models.organization import Organization

from repositories.organization_repository import (
    create_organization,
    get_organization,
    get_all_organizations,
    delete_organization
)


def create_organization_service(
    db: Session,
    data,
    created_by: int
):
    organization = Organization(
        name=data.name,
        industry=data.industry,
        website=data.website,
        address=data.address,
        logo=data.logo,
        created_by=created_by
    )

    return create_organization(
        db,
        organization
    )


def get_organization_service(
    db: Session,
    organization_id: int
):
    return get_organization(
        db,
        organization_id
    )


def get_all_organizations_service(
    db: Session
):
    return get_all_organizations(db)


def delete_organization_service(
    db: Session,
    organization_id: int
):
    organization = get_organization(
        db,
        organization_id
    )

    if not organization:
        return None

    delete_organization(
        db,
        organization
    )

    return True