from __future__ import annotations

import asyncio
import os
from pathlib import Path

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles

from backend.api.router import api_router
from backend.core.config import settings
from backend.models.schemas import SocketEvent
from backend.services import mock_data


BASE_DIR = Path(__file__).resolve().parents[1]
PUBLIC_DIR = BASE_DIR / "public"
FRONTEND_DIR = BASE_DIR / "frontend"
IS_VERCEL = os.getenv("VERCEL") == "1" or bool(os.getenv("VERCEL_ENV"))

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    docs_url="/api/docs",
    openapi_url="/api/openapi.json",
    redoc_url=None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins or ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

for directory_name in ("css", "js", "assets"):
    directory = PUBLIC_DIR / directory_name
    if directory.exists():
        app.mount(f"/{directory_name}", StaticFiles(directory=directory), name=directory_name)


def _page_response(primary_path: Path, fallback_path: Path, title: str) -> FileResponse | HTMLResponse:
    if primary_path.exists():
        return FileResponse(primary_path)
    if fallback_path.exists():
        return FileResponse(fallback_path)
    return HTMLResponse(
        f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>{title}</title>
            <style>
                body {{
                    margin: 0;
                    min-height: 100vh;
                    display: grid;
                    place-items: center;
                    background: #04050b;
                    color: #eef7ff;
                    font-family: Arial, sans-serif;
                }}
                main {{
                    max-width: 42rem;
                    padding: 2rem;
                    text-align: center;
                }}
                a {{
                    color: #63f1ff;
                }}
            </style>
        </head>
        <body>
            <main>
                <h1>{title}</h1>
                <p>Static frontend assets are unavailable, but the API is online.</p>
                <p><a href="/api/docs">Open API docs</a></p>
            </main>
        </body>
        </html>
        """,
        status_code=200,
    )


@app.get("/", include_in_schema=False)
async def landing_page() -> FileResponse | HTMLResponse:
    return _page_response(
        PUBLIC_DIR / "index.html",
        FRONTEND_DIR / "index.html",
        "Neural Nexus",
    )


@app.get("/dashboard", include_in_schema=False)
async def dashboard_page() -> FileResponse | HTMLResponse:
    return _page_response(
        PUBLIC_DIR / "dashboard" / "index.html",
        FRONTEND_DIR / "pages" / "dashboard.html",
        "Neural Nexus Dashboard",
    )


if not IS_VERCEL:
    @app.websocket("/ws/live")
    async def live_socket(websocket: WebSocket) -> None:
        await websocket.accept()
        try:
            while True:
                payload = SocketEvent(**mock_data.build_socket_event())
                await websocket.send_json(payload.model_dump())
                await asyncio.sleep(2.4)
        except WebSocketDisconnect:
            return
