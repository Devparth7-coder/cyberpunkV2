from fastapi import APIRouter

from backend.services import mock_data


router = APIRouter()


@router.get("/health", tags=["system"])
async def healthcheck() -> dict:
    return {"status": "ok", "service": "neural-nexus-api", "mode": "foundation"}


@router.get("/system/manifest", tags=["system"])
async def system_manifest() -> dict:
    return mock_data.get_system_manifest()

