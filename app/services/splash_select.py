import random
from datetime import datetime, timezone

from sqlalchemy import select, exists
from sqlalchemy.orm import Session

from app.models import (
    Campaign,
    CampaignStatus,
    Video,
    CampaignVideo,
    VideoStatus
)


def check_campaign_videos(db: Session):
    now = datetime.now(timezone.utc)

    stmt = (
        select(Campaign)
        .where(
            Campaign.status == CampaignStatus.ACTIVE,
            Campaign.start_date <= now,
            Campaign.end_date > now,
            exists(
                select(CampaignVideo.campaign_id)
                .join(Video, CampaignVideo.video_id == Video.id)
                .where(
                    CampaignVideo.campaign_id == Campaign.id,
                    Video.status == VideoStatus.ACTIVE
                )
            )
        )
    )

    return db.execute(stmt).scalars().all()


def select_campaign_video(db: Session):
    campaigns = check_campaign_videos(db)

    special_campaigns = [
        campaign for campaign in campaigns
        if campaign.title.lower() != "default"
    ]

    if special_campaigns:
        campaign = random.choice(special_campaigns)
    else:
        campaign = next(
            (
                campaign for campaign in campaigns
                if campaign.title.lower() == "default"
             ),
            None)

    if campaign is None:
        return None

    stmt = (
        select(Video)
        .join(CampaignVideo, CampaignVideo.video_id == Video.id)
        .where(
            CampaignVideo.campaign_id == campaign.id,
            Video.status == VideoStatus.ACTIVE,
        )
    )

    videos = db.scalars(stmt).all()

    if not videos:
        return None

    return random.choice(videos)


def get_splash_video(db: Session):
    return  select_campaign_video(db)