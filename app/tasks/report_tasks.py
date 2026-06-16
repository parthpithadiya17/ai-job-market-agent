from app.tasks.celery_tasks import celery_app

from app.db.database import SessionLocal

from app.services.report_service import generate_market_report

from app.services.n8n_service import send_report


@celery_app.task
def send_daily_report():

    db = SessionLocal()

    try:
        report = generate_market_report(db)

        send_report(report)

        return {"status": "success"}

    finally:
        db.close()
