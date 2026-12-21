import datetime
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import LoginEvent, User
from ..schemas import UserRegister, UserLogin, UserResponse, TokenResponse
from ..auth import (
    get_password_hash,
    verify_password,
    create_access_token,
    get_current_user,
    get_current_user_optional,
)

router = APIRouter(prefix="/api/auth", tags=["Auth"])


def _record_login_event(db: Session, user: User, event_type: str, request: Optional[Request] = None) -> None:
    ip = request.client.host if request and request.client else None
    ua = request.headers.get("user-agent", "")[:255] if request else None
    user.last_active = datetime.datetime.utcnow()
    ev = LoginEvent(
        user_id=user.id,
        event_type=event_type,
        ip_address=ip,
        user_agent=ua,
        is_active=(event_type != "logout"),
    )
    db.add(ev)
    db.commit()
    db.refresh(user)


@router.post("/register", response_model=TokenResponse)
def register(user_in: UserRegister, request: Request, db: Session = Depends(get_db)):
    username = user_in.username.strip()
    email = user_in.email.strip().lower()
    full_name = (user_in.full_name or username).strip() or username

    if len(username) < 2:
        raise HTTPException(status_code=400, detail="Username must be at least 2 characters")
    if len(user_in.password) < 4:
        raise HTTPException(status_code=400, detail="Password must be at least 4 characters")
    if db.query(User).filter(User.username == username).first():
        raise HTTPException(status_code=400, detail="Username already exists")
    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        email=email,
        username=username,
        full_name=full_name,
        hashed_password=get_password_hash(user_in.password),
        streak=0
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    _record_login_event(db, user, "register", request)

    token = create_access_token({"sub": user.username})
    return TokenResponse(
        access_token=token,
        token_type="bearer",
        user=UserResponse.model_validate(user)
    )


@router.post("/login", response_model=TokenResponse)
def login(user_in: UserLogin, request: Request, db: Session = Depends(get_db)):
    identifier = user_in.username_or_email.strip()
    user = db.query(User).filter(
        (User.username == identifier) | (User.email == identifier.lower())
    ).first()

    if not user or not verify_password(user_in.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username/email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    _record_login_event(db, user, "login", request)
    token = create_access_token({"sub": user.username})
    return TokenResponse(
        access_token=token,
        token_type="bearer",
        user=UserResponse.model_validate(user)
    )


@router.post("/demo", response_model=TokenResponse)
def demo_login(request: Request, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == "tanmay").first()
    if not user:
        user = User(
            email="tanmay@example.com",
            username="tanmay",
            full_name="Tanmay",
            hashed_password=get_password_hash("password123"),
            streak=0
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    _record_login_event(db, user, "demo", request)
    token = create_access_token({"sub": user.username})
    return TokenResponse(
        access_token=token,
        token_type="bearer",
        user=UserResponse.model_validate(user)
    )


@router.post("/logout")
def logout_user(
    request: Request,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user_optional),
):
    if current_user:
        db.query(LoginEvent).filter(
            LoginEvent.user_id == current_user.id,
            LoginEvent.is_active == True,
        ).update({"is_active": False})
        _record_login_event(db, current_user, "logout", request)
    return {"status": "logged_out"}


@router.get("/history")
def get_login_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    events = (
        db.query(LoginEvent)
        .filter(LoginEvent.user_id == current_user.id)
        .order_by(LoginEvent.created_at.desc())
        .limit(20)
        .all()
    )
    return [
        {
            "id": e.id,
            "event_type": e.event_type,
            "is_active": e.is_active,
            "created_at": e.created_at.isoformat() if e.created_at else "",
        }
        for e in events
    ]


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return UserResponse.model_validate(current_user)
