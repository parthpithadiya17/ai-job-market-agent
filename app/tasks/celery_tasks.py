from celery import Celery
from celery.schedules import crontab
from datetime import timedelta

from app.core.config import settings


celery_app = Celery(
    "job_market",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=["app.tasks.job_tasks", "app.tasks.report_tasks"],
)

celery_app.conf.update(
    task_serializer="json", result_serializer="json", accept_content=["json"]
)

celery_app.conf.beat_schedule = {
    "collect-jobs-every-minutes": {
        "task": "app.tasks.job_tasks.collect_job_task",
        "schedule": timedelta(minutes=1),
    },
    "daily-report": {
        "task": "app.tasks.report_tasks.send_daily_report",
        "schedule": crontab(minute=0, hour=9),
    },
}


celery_app.conf.timezone = "Asia/Kolkata"
