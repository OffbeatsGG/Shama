from __future__ import annotations

# Import Types
from typing import AsyncIterator

# Import Packages
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app) -> AsyncIterator[None]:
    print("Starting Server...")

    yield

    print("Shutting Down Server")
