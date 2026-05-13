from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models import api_key
from app.models.event import Event
from app.services.auth import get_current_user
from fastapi import Header, HTTPException
from app.models.api_key import APIKey
from worker.tasks import process_event

router = APIRouter()

@router.post("/events")
def create_event(
    event_name: str,
    x_api_key: str = Header(None),
    db: Session = Depends(get_db)
):
    if not x_api_key:
        raise HTTPException(status_code=401, detail="API key missing")

    api_key = db.query(APIKey).filter(APIKey.key == x_api_key).first()

    if not api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")

    # ✅ correct indentation
    process_event(event_name, api_key.organization_id)
    print("Event received:", event_name)

    return {"message": "Event queued"}