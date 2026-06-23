from pydantic import BaseModel


class OrganizationCreate(BaseModel):
    name: str
    industry: str | None = None
    website: str | None = None
    address: str | None = None
    logo: str | None = None


class OrganizationUpdate(BaseModel):
    name: str | None = None
    industry: str | None = None
    website: str | None = None
    address: str | None = None
    logo: str | None = None


class OrganizationResponse(BaseModel):
    id: int
    name: str
    industry: str | None = None
    website: str | None = None
    address: str | None = None
    logo: str | None = None
    created_by: int

    class Config:
        from_attributes = True