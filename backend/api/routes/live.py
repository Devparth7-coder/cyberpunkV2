from fastapi import APIRouter, Query

from backend.models.schemas import ActivityFeedItem, LiveStatus
from backend.services import mock_data


router = APIRouter(prefix="/live", tags=["live"])


@router.get("/status", response_model=LiveStatus)
async def live_status() -> LiveStatus:
    return LiveStatus(**mock_data.get_live_status())


@router.get("/feed", response_model=list[ActivityFeedItem])
async def live_feed(limit: int = Query(default=6, ge=1, le=12)) -> list[ActivityFeedItem]:
    return [ActivityFeedItem(**item) for item in mock_data.get_live_feed(limit)]

