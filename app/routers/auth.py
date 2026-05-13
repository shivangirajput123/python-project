from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.models.organization import Organization
from app.schemas.user import UserCreate, UserLogin
from app.services.auth import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])


# -------------------------
# Signup
# -------------------------
@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
    org = Organization(name=user.organization_name)
    db.add(org)
    db.commit()
    db.refresh(org)

    db_user = User(
        email=user.email,
        password=hash_password(user.password),
        organization_id=org.id
    )
    db.add(db_user)
    db.commit()

    return {"message": "User created"}


from fastapi.security import OAuth2PasswordRequestForm

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == form_data.username).first()

    if not db_user:
        raise HTTPException(status_code=400, detail="User not found")

    if not verify_password(form_data.password, db_user.password):
        raise HTTPException(status_code=400, detail="Invalid password")

    token = create_access_token({"user_id": db_user.id})

    return {
        "access_token": token,
        "token_type": "bearer"
    }

