from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.agents.scraper import collect_jobs
from app.agents.analyser import analyze_job

from app.services.job_service import save_job_insight
from app.tasks.job_tasks import collect_job_task

router = APIRouter()


@router.post("/collect-jobs")
def collect_jobs_endpoint(
    db: Session = Depends(get_db)
):

    task = collect_job_task.delay()

    return {
        "message":"Collection Started",
        "task_id":task.id
    }