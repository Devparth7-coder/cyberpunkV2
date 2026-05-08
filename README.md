# Neural Nexus

Neural Nexus is a futuristic browser-based AI gaming and coding universe built as a full-stack foundation for a cyberpunk multiplayer ecosystem. This first scaffold delivers a striking landing page, a dashboard preview, a FastAPI backend, realtime websocket activity, and a production-minded project structure we can extend through the later gameplay, AI, and social phases.

## What is included right now

- Immersive landing page with cyberpunk visual language, animated particles, live counters, and faux realtime activity
- Dashboard preview page for the player command center experience
- FastAPI backend with auth-ready endpoints, dashboard data, live activity feed, and websocket push updates
- JWT and bcrypt-ready security helpers
- PostgreSQL starter schema for the core game, social, economy, and tournament tables
- Docker Compose and Nginx reverse-proxy setup for local full-stack bootstrapping
- Architecture and roadmap docs to guide the next development phases

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

Open `http://127.0.0.1:8000`.

## Demo credentials

- Email: `demo@neuralnexus.ai`
- Password: `Neural#2026`

## Vercel note

- Root `main.py` re-exports `backend.main:app` so Vercel can auto-detect the FastAPI entrypoint.
- `pyproject.toml` also defines the `app` script explicitly for deployment discovery.
- `build.py` syncs `frontend/` into `public/` for Vercel-friendly static asset serving during builds.
