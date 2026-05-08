# Neural Nexus Architecture

## Experience Layer

- `frontend/index.html`: cinematic landing page for player acquisition and worldbuilding
- `frontend/pages/dashboard.html`: command-center preview for the logged-in player experience
- `frontend/js/*`: client-side animations, websocket consumption, and UI hydration

## Application Layer

- `backend/main.py`: FastAPI entrypoint, static serving, websocket stream, API mounting
- `backend/api/routes`: domain routes for auth, dashboard, live systems, and platform manifest data
- `backend/services/mock_data.py`: current simulation service used to create the illusion of a living world before persistence is wired up

## Data Layer

- PostgreSQL schema in `database/schema.sql` covers auth, profiles, factions, missions, tournaments, matches, chat, notifications, economy, and leaderboards
- Redis is reserved for presence, cache, rate limiting, and transient realtime state
- Celery is reserved for async tasks such as email verification, mission generation, moderation, and tournament scheduling

## Realtime Layer

- `GET /api/live/*` exposes pull-based status and event data
- `WS /ws/live` pushes periodic world activity and system state into the UI
- Future steps can add Socket.IO namespaces for chat, coding battles, and mini-games without changing the broader architecture

## Security Layer

- JWT and bcrypt helpers are scaffolded in `backend/core/security.py`
- The next iteration should add refresh tokens, role guards, OAuth, email verification, rate limiting, and trusted proxy configuration
- Docker sandboxing is planned for coding-arena code execution and should remain isolated from the web app container

## Deployment Shape

- FastAPI app container
- PostgreSQL container
- Redis container
- Nginx reverse proxy
- Future additions: worker container, beat or scheduler, monitoring, object storage, and CI/CD promotion flows

