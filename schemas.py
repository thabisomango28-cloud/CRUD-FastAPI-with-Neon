from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

# Speaker Schemas
class SpeakerBase(BaseModel):
    name: str
    email: str
    bio: Optional[str] = None

class SpeakerCreate(SpeakerBase):
    pass

class Speaker(SpeakerBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class SpeakerWithTalks(Speaker):
    talks: List["Talk"] = []

# Talk Schemas
class TalkBase(BaseModel):
    name: str
    description: Optional[str] = None
    duration_minutes: Optional[int] = None
    speaker_id: int

class TalkCreate(TalkBase):
    pass

class Talk(TalkBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Update forward references
SpeakerWithTalks.model_rebuild()