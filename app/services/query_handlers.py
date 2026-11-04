"""
Separate Database Lookup Logic
From Main Entry Point
"""
from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Video, Campaign


def get_video_or_404(db: Session, id: int):
    stmt = select(Video).where(Video.id == id)
    video = db.scalar(stmt)

    if video is None:
        raise HTTPException(
            status_code=404,
            detail="Video not found"
        )

    return video


def get_campaign_or_404(db: Session, id: int):
    stmt = select(Campaign).where(Campaign.id == id)
    campaign = db.scalar(stmt)

    if campaign is None:
        raise HTTPException(
            status_code=404,
            detail="Campaign not found"
        )

    return campaign


def save_refresh(db: Session, obj):
    db.commit()
    db.refresh(obj)
    return obj
