from app.agents.scraper import collect_jobs
from app.tasks.celery_tasks import celery_app
from app.db.database import SessionLocal
from app.services.job_service import save_job_insight

@celery_app.task
def collect_job_task():
    db = SessionLocal()
    try:
        jobs = collect_jobs()
        saved_count = 0

        for job in jobs:
            inserted = save_job_insight(db,job)

            if inserted:
                saved_count += 1
        return {
            "jobs_found":len(jobs),
            "jobs_saved":saved_count
        }
    finally:
        db.close()