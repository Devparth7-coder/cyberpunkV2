from fastapi import APIRouter

from backend.api.routes import auth, dashboard, live, system


api_router = APIRouter()
api_router.include_router(system.router)
api_router.include_router(auth.router)
api_router.include_router(dashboard.router)
api_router.include_router(live.router)

