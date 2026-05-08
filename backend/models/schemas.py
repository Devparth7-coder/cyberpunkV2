from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class UserSignupRequest(BaseModel):
    email: str = Field(min_length=5, max_length=120)
    username: str = Field(min_length=3, max_length=32, pattern=r"^[A-Za-z0-9_]+$")
    password: str = Field(min_length=8, max_length=128)


class UserLoginRequest(BaseModel):
    identity: str = Field(min_length=3, max_length=120)
    password: str = Field(min_length=8, max_length=128)


class ProfilePreview(BaseModel):
    handle: str
    email: str
    faction: str
    level: int


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    profile: ProfilePreview


class MissionPreview(BaseModel):
    title: str
    mission_type: str
    reward: str
    difficulty: Literal["easy", "medium", "hard", "elite"]
    eta_minutes: int


class MatchPreview(BaseModel):
    mode: str
    result: Literal["Victory", "Defeat", "MVP", "Top 3"]
    score: str
    reward_xp: int
    timestamp: str


class NotificationItem(BaseModel):
    title: str
    detail: str
    priority: Literal["low", "medium", "high", "critical"]


class AgentMessage(BaseModel):
    agent: str
    tone: Literal["mentor", "aggressive", "strategic", "guardian", "hacker"]
    message: str


class LeaderboardEntry(BaseModel):
    rank: int
    handle: str
    score: int
    specialty: str


class ActivityFeedItem(BaseModel):
    actor: str
    event: str
    target: str
    channel: str
    timestamp: str
    intensity: Literal["normal", "elevated", "critical"]


class LiveStatus(BaseModel):
    online_players: int
    active_matches: int
    running_tournaments: int
    credits_circulating: int
    ai_agents_online: int
    signal: str


class DashboardOverview(BaseModel):
    player_name: str
    level: int
    xp: int
    xp_to_next_level: int
    rank: str
    faction: str
    credits: int
    rare_tokens: int
    current_streak: int
    queue_wait_seconds: int
    tournament_name: str
    missions: list[MissionPreview]
    recent_matches: list[MatchPreview]
    online_friends: list[str]
    notifications: list[NotificationItem]
    ai_messages: list[AgentMessage]
    leaderboard: list[LeaderboardEntry]


class SystemModule(BaseModel):
    name: str
    state: Literal["live", "building", "planned"]
    description: str


class SystemManifest(BaseModel):
    project: str
    tagline: str
    phase: str
    modules: list[SystemModule]


class SocketEvent(BaseModel):
    event_type: str
    generated_at: str
    status: LiveStatus
    activity: ActivityFeedItem
