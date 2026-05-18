#!/usr/bin/env python3.14
from __future__ import annotations

# Import Packages
import uvicorn

# Import Utilities
import app.config

# Application Entrypoint
def main() -> int:
    uvicorn.run(
        "app.app:asgi_app",
        host=app.config.APP_HOST,
        port=app.config.APP_PORT,
        date_header=False,
        proxy_headers=True,
        server_header=False,
        
        headers=[],
    )
    return 0


# Start Application
if __name__ == "__main__":
    exit(main())
