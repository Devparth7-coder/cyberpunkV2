from fastapi import APIRouter, Query

from backend.models.schemas import DashboardOverview, LeaderboardEntry
from backend.services import mock_data


router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/overview", response_model=DashboardOverview)
async def dashboard_overview(identity: str | None = Query(default=None)) -> DashboardOverview:
    return DashboardOverview(**mock_data.get_dashboard_overview(identity))


@router.get("/leaderboard", response_model=list[LeaderboardEntry])
async def leaderboard(identity: str | None = Query(default=None)) -> list[LeaderboardEntry]:
    overview = mock_data.get_dashboard_overview(identity)
    return [LeaderboardEntry(**entry) for entry in overview["leaderboard"]]

