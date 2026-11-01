from operator import and_

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db
from app.models import Video, Campaign, CampaignVideo
from app.services.splash_select import get_splash_video
from app.schemas.video import (
    VideoResponse,
    VideoCreate,
    VideoUpdate,
    VideoStatusUpdate
)
from app.schemas.campaign import (
    CampaignResponse,
    CampaignCreate,
    CampaignVideoAdd,
    CampaignDetailResponse,
    CampaignUpdate,
    CampaignStatusUpdate
)

app = FastAPI(
    title="Stroll Splash API",
    description="Stroll Splash API is used for"
                "handling dynamic splash screens.",
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Stroll Splash API",
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/videos", response_model=list[VideoResponse])
def get_videos(db: Session = Depends(get_db)):
    stmt = select(Video)
    videos = db.scalars(stmt).all()
    return videos


@app.post("/videos", response_model=VideoResponse)
def post_videos(data: VideoCreate, db: Session = Depends(get_db)):
    video = Video(title=data.title, url=data.url)
    db.add(video)
    db.commit()
    db.refresh(video)
    return video


@app.get("/videos/{id}", response_model=VideoResponse)
def get_video(id: int, db: Session = Depends(get_db)):
    stmt = select(Video).where(Video.id == id)
    video = db.scalar(stmt)

    if video is None:
        raise HTTPException(
            status_code=404,
            detail="Video not found"
        )

    return video


@app.put("/videos/{id}", response_model=VideoResponse)
def update_video(id: int, data: VideoUpdate, db: Session = Depends(get_db)):
    stmt = select(Video).where(Video.id == id)
    video = db.scalar(stmt)
    if video is None:
        raise HTTPException(
            status_code=404,
            detail="Video not found"
        )

    video.title = data.title
    video.url = data.url

    db.commit()
    db.refresh(video)

    return video


@app.delete("/videos/{id}", status_code=204)
def delete_video(id: int, db: Session = Depends(get_db)):
    stmt = select(Video).where(Video.id == id)
    video = db.scalar(stmt)

    if video is None:
        raise HTTPException(
            status_code=404,
            detail="Video not found"
        )

    db.delete(video)
    db.commit()


@app.get("/campaigns", response_model=list[CampaignResponse])
def get_campaigns(db: Session = Depends(get_db)):
    stmt = select(Campaign)
    campaign = db.scalars(stmt).all()
    return campaign


@app.post("/campaigns", response_model=CampaignResponse)
def create_campaign(data: CampaignCreate, db: Session = Depends(get_db)):
    campaign = Campaign(
        title=data.title,
        start_date=data.start_date,
        end_date=data.end_date
    )
    db.add(campaign)
    db.commit()
    db.refresh(campaign)
    return campaign


@app.post("/campaigns/{id}/videos", response_model=CampaignResponse)
def add_videos(data: CampaignVideoAdd, id: int, db: Session = Depends(get_db)):
    if not data.video_ids:
        raise HTTPException(
            status_code=400,
            detail="No videos were provided"
        )

    stmt = select(Campaign).where(Campaign.id == id)
    campaign = db.scalar(stmt)

    if campaign is None:
        raise HTTPException(
            status_code=404,
            detail="Campaign not found"
        )

    stmt = select(Video).where(Video.id.in_(data.video_ids))
    videos = db.scalars(stmt).all()

    if len(data.video_ids) != len(set(data.video_ids)):
        raise HTTPException(
            status_code=400,
            detail="Duplicate video IDs are not allowed"
        )

    if len(videos) != len(set(data.video_ids)):
        raise HTTPException(
            status_code=404,
            detail="One or more videos not found")

    stmt = select(CampaignVideo).where(
        CampaignVideo.campaign_id == campaign.id,
        CampaignVideo.video_id.in_(data.video_ids)
    )

    existing_videos = db.scalars(stmt).all()

    if existing_videos:
        raise HTTPException(
            status_code=409,
            detail="One or more videos have"
                   "already been added to this campaign"
        )

    for video in videos:
        association = CampaignVideo(video_id=video.id, campaign_id=campaign.id)
        db.add(association)
    db.commit()
    db.refresh(campaign)
    return campaign


@app.get("/campaigns/{id}", response_model=CampaignDetailResponse)
def get_campaign(id: int, db: Session = Depends(get_db)):
    stmt = select(Campaign).where(Campaign.id == id)
    campaign = db.scalar(stmt)

    if campaign is None:
        raise HTTPException(
            status_code=404,
            detail="Campaign not found"
        )

    return {
        "id": campaign.id,
        "title": campaign.title,
        "start_date": campaign.start_date,
        "end_date": campaign.end_date,
        "status": campaign.status,
        "created_at": campaign.created_at,
        "videos": [
            association.video
            for association in campaign.campaign_videos
        ]
    }


@app.put("/campaigns/{id}", response_model=CampaignResponse)
def update_campaign(id: int, data: CampaignUpdate,
                    db: Session = Depends(get_db)):
    stmt = select(Campaign).where(Campaign.id == id)
    campaign = db.scalar(stmt)

    if campaign is None:
        raise HTTPException(
            status_code=404,
            detail="Campaign not found"
        )

    campaign.title = data.title
    campaign.start_date = data.start_date
    campaign.end_date = data.end_date

    db.commit()
    db.refresh(campaign)

    return campaign


@app.patch("/campaigns/{id}/status", response_model=CampaignResponse)
def update_campaign_status(
        id: int,
        data: CampaignStatusUpdate,
        db: Session = Depends(get_db)
):
    stmt = select(Campaign).where(Campaign.id == id)
    campaign = db.scalar(stmt)

    if campaign is None:
        raise HTTPException(status_code=404, detail="Campaign not found")

    campaign.status = data.status

    db.commit()
    db.refresh(campaign)

    return campaign


@app.patch("/videos/{id}/status", response_model=VideoResponse)
def update_video_status(id: int, data: VideoStatusUpdate,
                        db: Session = Depends(get_db)):
    stmt = select(Video).where(Video.id == id)
    video = db.scalar(stmt)

    if video is None:
        raise HTTPException(status_code=404, detail="Video not found")

    video.status = data.status

    db.commit()
    db.refresh(video)

    return video


@app.delete("/campaigns/{id}", status_code=204)
def delete_campaign(id: int, db: Session = Depends(get_db)):
    stmt = select(Campaign).where(Campaign.id == id)
    campaign = db.scalar(stmt)

    if campaign is None:
        raise HTTPException(status_code=404, detail="Campaign not found")

    db.delete(campaign)
    db.commit()


@app.delete("/campaigns/{id}/videos/{video_id}", status_code=204)
def delete_campaign_video(id: int, video_id: int,
                          db: Session = Depends(get_db)):

    stmt = (select(CampaignVideo)
            .where(CampaignVideo.campaign_id == id,
                   CampaignVideo.video_id == video_id)
            )
    association = db.scalar(stmt)

    if association is None:
        raise HTTPException(
            status_code=404,
            detail="Video is not associated with this campaign"
        )

    db.delete(association)
    db.commit()


@app.get("/splash", response_model=VideoResponse)
def get_splash(db: Session = Depends(get_db)):
    video = get_splash_video(db)

    if video is None:
        raise HTTPException(
            status_code=404,
            detail="No splash video is currently available"
        )
    return video