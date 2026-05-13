from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.database import Base

class APIKey(Base):
    __tablename__ = "api_keys"

    id = Column(Integer, primary_key=True, index=True)
    key = Column(String, unique=True, index=True)
    organization_id = Column(Integer, ForeignKey("organizations.id"))