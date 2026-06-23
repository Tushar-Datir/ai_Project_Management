from fastapi import FastAPI

from api.auth import router as auth_router
from api.admin import router as admin_router

app = FastAPI(
    title="AI Project Management API",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(admin_router)

from api.organization import (
    router as organization_router
)

app.include_router(
    organization_router
)

@app.get("/")
def home():
    return {
        "message": "AI Project Management API Running"
    }