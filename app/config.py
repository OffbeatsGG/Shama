from __future__ import annotations

# Import Packages
import os
from dotenv import load_dotenv
from urllib.parse import quote


# Load DotEnv Config
load_dotenv()


# Reader Functions
def read_bool(value: str) -> bool:
    return value.lower() in ("true", "yes", "on", "1")


# Read Config
APP_HOST = os.getenv("APP_HOST", "0.0.0.0")
APP_PORT = int(os.getenv("APP_PORT", 40106))
