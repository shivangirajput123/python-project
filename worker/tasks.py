from worker.celery_worker import celery_app
from app.db.database import SessionLocal
from app.models.event import Event


@celery_app.task
def process_event(event_name, organization_id):
    db = SessionLocal()

    event = Event(
        event_name=event_name,
        organization_id=organization_id
    )

    db.add(event)
    db.commit()
    db.close()