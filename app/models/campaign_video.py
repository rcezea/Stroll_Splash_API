from sqlalchemy.orm import mapped_column, relationship, Mapped
from sqlalchemy import Integer, ForeignKey
from app.database import Base


class CampaignVideo(Base):
    __tablename__ = "campaign_videos"

    campaign_id: Mapped[int] = (
        mapped_column(Integer,
                      ForeignKey('campaigns.id'),
                      primary_key=True)
    )
    video_id: Mapped[int] = (
        mapped_column(Integer,
                      ForeignKey('video.id'),
                      primary_key=True)
    )
    campaign = (
        relationship("Campaign",
                     back_populates="campaign_videos")
    )
    video = (
        relationship("Video",
                     back_populates="campaign_videos")
    )
