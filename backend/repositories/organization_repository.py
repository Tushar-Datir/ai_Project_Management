from sqlalchemy.orm import Session

from models.organization import Organization


def create_organization(
    db: Session,
    organization: Organization
):
    db.add(organization)
    db.commit()
    db.refresh(organization)

    return organization


def get_organization(
    db: Session,
    organization_id: int
):
    return (
        db.query(Organization)
        .filter(
            Organization.id == organization_id
        )
        .first()
    )


def get_all_organizations(
    db: Session
):
    return db.query(
        Organization
    ).all()


def delete_organization(
    db: Session,
    organization: Organization
):
    db.delete(organization)
    db.commit()