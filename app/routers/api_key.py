from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.api_key import APIKey
from app.services.api_key import generate_api_key
from app.services.auth import get_current_user

router = APIRouter(prefix="/api-key", tags=["API Key"])


@router.post("/")
def create_api_key(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    key = generate_api_key()

    api_key = APIKey(
        key=key,
        organization_id=current_user.organization_id
    )

    db.add(api_key)
    db.commit()

    return {"api_key": key}