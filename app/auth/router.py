from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.user import UserSignup
from app.auth.security import hash_password
from app.services.email_service import send_verification_email
from fastapi import Query
from fastapi.responses import RedirectResponse
from app.schemas.user import UserLogin
from app.auth.security import verify_password, create_access_token
from app.auth.dependencies import get_current_user


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/signup")
async def signup(user: UserSignup, db: Session = Depends(get_db)):

    # Password match check
    if user.password != user.confirm_password:
        raise HTTPException(
            status_code=400,
            detail="Passwords do not match"
        )

    # Existing email check
    existing_user = db.query(User).filter(User.email == user.email).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # Create user
    new_user = User(
        email=user.email,
        password_hash=hash_password(user.password),
        is_verified=False,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    await send_verification_email(
    new_user.email,
    new_user.verification_token
)

    return {
    "success": True,
    "message": "Registration successful. Please check your email to verify your account."
}

@router.get("/verify-email")
def verify_email(
    token: str = Query(...),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(
        User.verification_token == token
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="Invalid verification link"
        )

    user.is_verified = True
    user.verification_token = None

    db.commit()

    # Redirect to your frontend login page
    return RedirectResponse(
        url="http://localhost:5173/login?verified=true"
    )

@router.post("/login")
def login(
    user: UserLogin,
    db: Session = Depends(get_db),
):
    db_user = (
        db.query(User)
        .filter(User.email == user.email)
        .first()
    )

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(
        user.password,
        db_user.password_hash,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not db_user.is_verified:
        raise HTTPException(
            status_code=403,
            detail="Please verify your email first."
        )

    token = create_access_token(
        {
            "sub": db_user.email
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer",
        "email": db_user.email,
    }

@router.get("/me")
def get_me(
    current_user: User = Depends(get_current_user),
):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "is_verified": current_user.is_verified,
        "created_at": current_user.created_at,
    }

@router.post("/logout")
def logout():
    return {
        "success": True,
        "message": "Logged out successfully. Please remove the token from the client."
    }