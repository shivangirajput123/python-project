from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime

from app.db.database import get_db
from app.models.event import Event
from app.services.auth import get_current_user

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/")
def get_dashboard(
    start_date: str = Query(None),
    end_date: str = Query(None),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    # 🔥 ADD THIS BLOCK HERE
    query = db.query(Event).filter(
        Event.organization_id == current_user.organization_id
    )

    if start_date:
        query = query.filter(Event.timestamp >= start_date)

    if end_date:
        query = query.filter(Event.timestamp <= end_date)

    # -------------------------
    # Total events
    # -------------------------
    total_events = query.count()

    # -------------------------
    # Events per day
    # -------------------------
    results = query.with_entities(
        func.date(Event.timestamp).label("date"),
        func.count(Event.id).label("count")
    ).group_by(
        func.date(Event.timestamp)
    ).all()

    events_per_day = [
        {"date": str(r.date), "count": r.count}
        for r in results
    ]

    # -------------------------
    # Event types
    # -------------------------
    event_types = query.with_entities(
        Event.event_name,
        func.count(Event.id).label("count")
    ).group_by(
        Event.event_name
    ).all()

    event_type_data = [
        {"event_name": e.event_name, "count": e.count}
        for e in event_types
    ]

    return {
        "total_events": total_events,
        "events_per_day": events_per_day,
        "event_types": event_type_data
    }