from datetime import datetime
import enum

from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING
from app.database import Base
from sqlalchemy import Integer, String, Enum, DateTime, func


if TYPE_CHECKING:
    from models import CampaignVideo


class CampaignStatus(enum.Enum):
    ACTIVE = 'active'
    DRAFT = 'draft'
    ARCHIVED = 'archived'


class Campaign(Base):
    __tablename__ = "campaigns"

    id: Mapped[int] = (
        mapped_column(Integer,
                      primary_key=True,
                      nullable=False)
    )
    title: Mapped[str] = (
        mapped_column(String,
                      index=True,
                      nullable=False)
    )
    start_date: Mapped[datetime] = (
        mapped_column(DateTime(timezone=True),
                      nullable=False))
    end_date: Mapped[datetime] = (
        mapped_column(DateTime(timezone=True),
                      nullable=False)
    )
    status: Mapped[CampaignStatus] = (
        mapped_column(Enum(CampaignStatus),
                      index=True,
                      nullable=False,
                      default=CampaignStatus.DRAFT)
    )
    created_at: Mapped[datetime] = (
        mapped_column(DateTime(timezone=True),
                      nullable=False,
                      server_default=func.now())
    )
    campaign_videos: Mapped[list["CampaignVideo"]] = (
        relationship(back_populates="campaign",
                     cascade="all, delete, delete-orphan"))

