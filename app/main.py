from fastapi import FastAPI
from app.db.database import Base, engine
from app.routers import auth, event
from app.routers import dashboard
from app.models import api_key
from app.routers import api_key



app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(event.router)
app.include_router(dashboard.router)
app.include_router(api_key.router)