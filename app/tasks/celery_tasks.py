from celery import Celery
from celery.schedules import crontab
from datetime import timedelta
import app.tasks.report_tasks

celery_app = Celery(
    "job_market",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
    include=["app.tasks.job_tasks"],
)

celery_app.conf.update(
    task_serializer="json", result_serializer="json", accept_content=["json"]
)

# Celery Beat Schedule
# celery_app.conf.beat_schedule = {
#     "collect-jobs-every-6-hours":{
#         "task":
#         "app.tasks.job_tasks.collect_job_task",
#         "schedule":crontab(minute=0,hour="*/6")
#     }
# }

celery_app.conf.beat_schedule = {
    "collect-jobs-every-minutes": {
        "task": "app.tasks.job_tasks.collect_job_task",
        "schedule": timedelta(minutes=1),
    }
}

celery_app.conf.timezone = "Asia/Kolkata"

celery_app.conf.beat_schedule = {
    "daily-report": {"task": "app.tasks.report_tasks.send_daily_report", "schedule": 60}
}
