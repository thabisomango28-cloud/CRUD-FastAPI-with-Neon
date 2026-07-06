from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

class Speaker(Base):
    __tablename__ = "speakers"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True)
    bio = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    talks = relationship("Talk", back_populates="speaker", cascade="all, delete-orphan")

class Talk(Base):
    __tablename__ = "talks"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    duration_minutes = Column(Integer)
    speaker_id = Column(Integer, ForeignKey("speakers.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    speaker = relationship("Speaker", back_populates="talks")