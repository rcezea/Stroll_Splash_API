from datetime import datetime, timezone

from pydantic import BaseModel, ConfigDict

from app.models import CampaignStatus
from pydantic import model_validator
from app.schemas.video import VideoResponse


class CampaignResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    start_date: datetime
    end_date: datetime
    status: CampaignStatus
    created_at: datetime


class CampaignCreate(BaseModel):
    title: str
    start_date: datetime
    end_date: datetime

    @model_validator(mode="after")
    def validate_dates(self):
        if self.start_date >= self.end_date:
            raise ValueError("Start date must be before end date.")
        return self


class CampaignUpdate(BaseModel):
    title: str
    start_date: datetime
    end_date: datetime

    @model_validator(mode="after")
    def validate_dates(self):
        if self.start_date >= self.end_date:
            raise ValueError("Start date must be before end date.")
        return self


class CampaignVideoAdd(BaseModel):
    video_ids: list[int]


class CampaignDetailResponse(CampaignResponse):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    start_date: datetime
    end_date: datetime
    videos: list[VideoResponse]


class CampaignStatusUpdate(BaseModel):
    status: CampaignStatus
