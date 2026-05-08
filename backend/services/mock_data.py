from __future__ import annotations

import secrets
from datetime import UTC, datetime, timedelta
from uuid import uuid4

from backend.core.security import get_password_hash, verify_password


_handles = [
    "CipherRift",
    "NovaHex",
    "PulseZero",
    "GlitchSaint",
    "VectorBloom",
    "QuantumLynx",
    "AetherByte",
    "ShadowKernel",
]
_factions = ["Hackers", "Guardians", "AI Rebels", "Cyber Warriors"]
_events = [
    "breached a code vault in",
    "won a ranked clash inside",
    "triggered an elite mission across",
    "secured a faction uplink near",
    "dominated the reaction arena on",
    "deployed a guardian protocol in",
]
_targets = [
    "Sector-7",
    "The Neon Arena",
    "Ghost Grid",
    "Signal Bastion",
    "Pulse District",
    "The Quantum Courts",
]
_channels = ["global", "arena", "missions", "factions", "tournament", "economy"]
_agent_messages = [
    ("Agent Nova", "strategic", "Spectator counts are rising. Queue pressure suggests a tournament spike."),
    ("Agent Kairo", "hacker", "Your code execution tempo is ahead of the sector average by 12 percent."),
    ("Agent Solace", "mentor", "A hidden mission is close. Chain one more win to unlock it."),
    ("Agent Ward", "guardian", "Faction defenses are stable, but rival pings are forming at the outer mesh."),
]


def _utc_now() -> datetime:
    return datetime.now(UTC)


def _format_time(moment: datetime) -> str:
    return moment.strftime("%H:%M UTC")


def _normalize(value: str) -> str:
    return value.strip().lower()


def _base_level(username: str) -> int:
    return 10 + (sum(ord(char) for char in username) % 30)


def _safe_password_hash(password: str) -> str:
    # Keep the mock service bootable even if bcrypt backends behave differently
    # in constrained serverless environments. Production auth should always use
    # the real hashed path.
    try:
        return get_password_hash(password)
    except Exception:
        return f"plain::{password}"


def _password_matches(password: str, stored_password: str) -> bool:
    if stored_password.startswith("plain::"):
        return secrets.compare_digest(password, stored_password.removeprefix("plain::"))

    try:
        return verify_password(password, stored_password)
    except Exception:
        return False


_demo_user = {
    "id": str(uuid4()),
    "email": "demo@neuralnexus.ai",
    "username": "CipherRift",
    "password_hash": "plain::Neural#2026",
    "faction": "AI Rebels",
    "level": 28,
}

USERS_BY_EMAIL: dict[str, dict] = {_normalize(_demo_user["email"]): _demo_user}
USERS_BY_USERNAME: dict[str, dict] = {_normalize(_demo_user["username"]): _demo_user}


def register_user(email: str, username: str, password: str) -> dict:
    normalized_email = _normalize(email)
    normalized_username = _normalize(username)
    if normalized_email in USERS_BY_EMAIL:
        raise ValueError("An account with this email already exists.")
    if normalized_username in USERS_BY_USERNAME:
        raise ValueError("This username is already taken.")

    user = {
        "id": str(uuid4()),
        "email": email,
        "username": username,
        "password_hash": _safe_password_hash(password),
        "faction": _factions[len(username) % len(_factions)],
        "level": _base_level(username),
    }
    USERS_BY_EMAIL[normalized_email] = user
    USERS_BY_USERNAME[normalized_username] = user
    return user


def authenticate_user(identity: str, password: str) -> dict | None:
    normalized_identity = _normalize(identity)
    user = USERS_BY_EMAIL.get(normalized_identity) or USERS_BY_USERNAME.get(normalized_identity)
    if not user or not _password_matches(password, user["password_hash"]):
        return None
    return user


def get_profile_preview(identity: str | None = None) -> dict:
    user = None
    if identity:
        normalized_identity = _normalize(identity)
        user = USERS_BY_EMAIL.get(normalized_identity) or USERS_BY_USERNAME.get(normalized_identity)
    user = user or _demo_user
    return {
        "handle": user["username"],
        "email": user["email"],
        "faction": user["faction"],
        "level": user["level"],
    }


def get_live_status() -> dict:
    now = _utc_now()
    return {
        "online_players": 12480 + now.minute * 13 + now.second,
        "active_matches": 318 + (now.second % 31),
        "running_tournaments": 14 + (now.minute % 3),
        "credits_circulating": 1845000 + now.minute * 5400 + now.second * 75,
        "ai_agents_online": 128 + (now.second % 9),
        "signal": [
            "Neural grid synchronized",
            "Faction lattice stable",
            "Tournament uplink nominal",
            "AI mission engine accelerating",
        ][now.second % 4],
    }


def get_live_feed(limit: int = 6) -> list[dict]:
    now = _utc_now()
    items: list[dict] = []
    for index in range(limit):
        items.append(
            {
                "actor": _handles[(now.second + index) % len(_handles)],
                "event": _events[(now.minute + index) % len(_events)],
                "target": _targets[(now.second + index * 2) % len(_targets)],
                "channel": _channels[index % len(_channels)],
                "timestamp": _format_time(now - timedelta(minutes=index * 3 + 1)),
                "intensity": ["critical", "elevated", "normal"][index % 3],
            }
        )
    return items


def get_dashboard_overview(identity: str | None = None) -> dict:
    profile = get_profile_preview(identity)
    level = profile["level"]
    xp = level * 670 + 480
    return {
        "player_name": profile["handle"],
        "level": level,
        "xp": xp,
        "xp_to_next_level": xp + 2840,
        "rank": "Diamond // Sector 7",
        "faction": profile["faction"],
        "credits": 74250,
        "rare_tokens": 19,
        "current_streak": 12,
        "queue_wait_seconds": 18,
        "tournament_name": "Neon Eclipse Open",
        "missions": [
            {
                "title": "Zero-Day Extraction",
                "mission_type": "coding",
                "reward": "+650 XP / 2400 Credits",
                "difficulty": "hard",
                "eta_minutes": 18,
            },
            {
                "title": "Arena Reflex Trial",
                "mission_type": "gaming",
                "reward": "+480 XP / Rare Token",
                "difficulty": "medium",
                "eta_minutes": 9,
            },
            {
                "title": "Faction Relay Breach",
                "mission_type": "faction",
                "reward": "+910 XP / Reputation",
                "difficulty": "elite",
                "eta_minutes": 24,
            },
        ],
        "recent_matches": [
            {
                "mode": "1v1 Speed Coding",
                "result": "Victory",
                "score": "3 / 3 test suites cleared",
                "reward_xp": 420,
                "timestamp": "03m ago",
            },
            {
                "mode": "Cyber Maze Squad",
                "result": "MVP",
                "score": "1st place / 8 teams",
                "reward_xp": 315,
                "timestamp": "19m ago",
            },
            {
                "mode": "Reaction Arena",
                "result": "Top 3",
                "score": "98.2 percentile",
                "reward_xp": 180,
                "timestamp": "41m ago",
            },
        ],
        "online_friends": ["NovaHex", "PulseZero", "AetherByte", "VantaLoop", "GridMonk"],
        "notifications": [
            {
                "title": "Faction war window opened",
                "detail": "Hackers and Guardians are contesting Sector-7 for the next 42 minutes.",
                "priority": "critical",
            },
            {
                "title": "Tournament queue expanding",
                "detail": "Neon Eclipse Open now supports solo, duo, and guild entries.",
                "priority": "high",
            },
            {
                "title": "Marketplace surge",
                "detail": "Holographic weapon skins are trading 18 percent above baseline.",
                "priority": "medium",
            },
        ],
        "ai_messages": [
            {"agent": agent, "tone": tone, "message": message}
            for agent, tone, message in _agent_messages[:3]
        ],
        "leaderboard": [
            {"rank": 1, "handle": "NovaHex", "score": 19840, "specialty": "Algorithm Blitz"},
            {"rank": 2, "handle": "CipherRift", "score": 19320, "specialty": "Faction Warfare"},
            {"rank": 3, "handle": "GlitchSaint", "score": 18970, "specialty": "Arena Control"},
            {"rank": 4, "handle": "QuantumLynx", "score": 18420, "specialty": "Speed Solves"},
        ],
    }


def get_system_manifest() -> dict:
    return {
        "project": "Neural Nexus",
        "tagline": "AI powered cyberpunk gaming, coding, and social universe",
        "phase": "Phase 1 Foundation",
        "modules": [
            {
                "name": "Landing Experience",
                "state": "live",
                "description": "Hero universe, live counters, and animated cyberpunk storytelling.",
            },
            {
                "name": "Command Dashboard",
                "state": "live",
                "description": "Player command center preview with missions, matches, and AI signals.",
            },
            {
                "name": "Authentication Core",
                "state": "building",
                "description": "JWT-ready signup and login flows prepared for persistent storage.",
            },
            {
                "name": "Realtime Layer",
                "state": "live",
                "description": "Websocket activity feed for the living-world illusion and future chat/game sync.",
            },
            {
                "name": "Coding Battle Arena",
                "state": "planned",
                "description": "Containerized code execution, ranked matchmaking, and tournament battle rooms.",
            },
            {
                "name": "Digital Economy",
                "state": "planned",
                "description": "Credits, rare tokens, inventory, and marketplace trading systems.",
            },
        ],
    }


def build_socket_event() -> dict:
    return {
        "event_type": "signal_update",
        "generated_at": _utc_now().isoformat(),
        "status": get_live_status(),
        "activity": get_live_feed(limit=1)[0],
    }
