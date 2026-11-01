from datetime import datetime
from app.models import VideoStatus

from pydantic import BaseModel, ConfigDict


class VideoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    url: str
    status: VideoStatus
    created_at: datetime


class VideoCreate(BaseModel):
    title: str
    url: str


class VideoUpdate(BaseModel):
    title: str
    url: str


class VideoStatusUpdate(BaseModel):
    status: VideoStatus