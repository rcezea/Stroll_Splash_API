from datetime import datetime
import enum

from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING
from app.database import Base
from sqlalchemy import Integer, String, Enum, DateTime, func

if TYPE_CHECKING:
    from models import CampaignVideo


class VideoStatus(enum.Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    INACTIVE = "inactive"


class Video(Base):
    __tablename__ = "video"

    id: Mapped[int] = (
        mapped_column(Integer,
                      primary_key=True,
                      nullable=False,
                      index=True)
    )
    title: Mapped[str] = (
        mapped_column(String(255),
                      nullable=False)
    )
    url: Mapped[str] = (
        mapped_column(String(2000),
                      nullable=False)
    )
    status: Mapped[VideoStatus] = (
        mapped_column(Enum(VideoStatus),
                      nullable=False,
                      default=VideoStatus.DRAFT)
    )
    created_at: Mapped[datetime] = (
        mapped_column(DateTime(timezone=True),
                      nullable=False,
                      server_default=func.now())
    )
    campaign_videos: Mapped[list["CampaignVideo"]] = (
        relationship(back_populates="video",
                     cascade="all, delete,delete-orphan")
    )
