from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.trend_service import (
    get_skill_trends,
    get_experience_trends,
    get_job_trends,
    get_location_trends,
    get_salary_trends,
)
from app.services.report_service import generate_market_report
from app.services.dashboard_service import get_dashboard_stats
from app.services.job_service import get_recent_jobs, search_jobs
from app.services.source_trend_service import get_source_trends

router = APIRouter()


@router.get("/trends/skills")
def skill_trends(db: Session = Depends(get_db), days: int = 30):
    return get_skill_trends(db, days=days)


@router.get("/trends/experience")
def experience_trends(days: int = 30, db: Session = Depends(get_db)):
    return get_experience_trends(db, days=days)


@router.get("/market-report")
def market_report(db: Session = Depends(get_db)):
    return generate_market_report(db)


@router.get("/stats")
def dashboard_stats(db: Session = Depends(get_db)):
    return get_dashboard_stats(db)


@router.get("/jobs/recent")
def recent_jobs(limit: int = 20, db: Session = Depends(get_db)):
    return get_recent_jobs(db=db, limit=limit)


@router.get("/jobs/search")
def search_jobs_endpoint(q: str = "", db: Session = Depends(get_db)):
    return search_jobs(db, q)


@router.get("/trends/jobs")
def job_trends(db: Session = Depends(get_db)):
    return get_job_trends(db)


@router.get("/trends/sources")
def source_trends(db: Session = Depends(get_db)):
    return get_source_trends(db)


@router.get("/trends/location")
def location_trends(db: Session = Depends(get_db)):

    return get_location_trends(db)


@router.get("/trends/salary")
def salary_trends(db: Session = Depends(get_db)):

    return get_salary_trends(db)
