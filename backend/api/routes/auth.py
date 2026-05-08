from datetime import timedelta

from fastapi import APIRouter, HTTPException, status

from backend.core.config import settings
from backend.core.security import create_access_token
from backend.models.schemas import AuthResponse, ProfilePreview, UserLoginRequest, UserSignupRequest
from backend.services import mock_data


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/signup", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
async def signup(payload: UserSignupRequest) -> AuthResponse:
    try:
        user = mock_data.register_user(
            email=payload.email,
            username=payload.username,
            password=payload.password,
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc

    token = create_access_token(
        subject=user["email"],
        expires_delta=timedelta(minutes=settings.access_token_expire_minutes),
    )
    profile = ProfilePreview(
        handle=user["username"],
        email=user["email"],
        faction=user["faction"],
        level=user["level"],
    )
    return AuthResponse(
        access_token=token,
        expires_in=settings.access_token_expire_minutes * 60,
        profile=profile,
    )


@router.post("/login", response_model=AuthResponse)
async def login(payload: UserLoginRequest) -> AuthResponse:
    user = mock_data.authenticate_user(payload.identity, payload.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials.")

    token = create_access_token(
        subject=user["email"],
        expires_delta=timedelta(minutes=settings.access_token_expire_minutes),
    )
    profile = ProfilePreview(
        handle=user["username"],
        email=user["email"],
        faction=user["faction"],
        level=user["level"],
    )
    return AuthResponse(
        access_token=token,
        expires_in=settings.access_token_expire_minutes * 60,
        profile=profile,
    )

