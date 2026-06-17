from fastapi import FastAPI
from sqlalchemy import text

from app.api.health import router as health_router
from app.api.insights import router as insights_router
from app.api.jobs import router as jobs_router
from app.db.models import Base
from app.db.database import engine
from app.api.qa import router as qa_router


def init_database():
    with engine.begin() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))

    Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Job Market Intelligence Agent",version="1.0.0")


@app.on_event("startup")
def startup():
    init_database()


app.include_router(health_router,tags=["health"])
app.include_router(insights_router,tags=["Insights"])
app.include_router(jobs_router,tags=["Jobs"])
app.include_router(qa_router,tags=["Q&A"])
