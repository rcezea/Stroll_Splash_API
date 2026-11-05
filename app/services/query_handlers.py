"""
Separate Database Lookup Logic
From Main Entry Point
"""
import logging
from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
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
    try:
        db.commit()
        db.refresh(obj)
        return obj
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="An error occurred. Please try again."
        )


def delete_and_commit(db: Session, obj):
    try:
        db.delete(obj)
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="An error occurred. Please try again."
        )
