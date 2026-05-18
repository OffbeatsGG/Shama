from __future__ import annotations

# Import Packages
from fastapi import APIRouter


# Define Router
router = APIRouter()


# Index Route
@router.get("/{path:path}")
async def index():
    return {"message": "Hello!"}

@router.post("/{path:path}")
async def index():
    return {"message": "Hello!"}
