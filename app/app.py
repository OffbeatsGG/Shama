from __future__ import annotations

# Import Types
from typing import Any

# Import Packages
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
import starlette.routing

# Import Utilities
import app.config
from app.lifespan import lifespan

# Import Routes
from app.routes.api import router as api_router
from app.routes.websocket import router as websocket_router


# Init Routes
def init_routes(asgi_app: FastAPI) -> None:
    asgi_app.include_router(api_router)
    asgi_app.include_router(websocket_router)


# App Factory
def create_app() -> FastAPI:
    asgi_app = FastAPI(lifespan=lifespan)
    #init_middlewares(asgi_app)
    init_routes(asgi_app)
    return asgi_app


# Define ASGI App
asgi_app = create_app()
