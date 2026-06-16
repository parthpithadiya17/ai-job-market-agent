from sqlalchemy import Column, Integer, String, Text, JSON, DateTime

from sqlalchemy.orm import declarative_base
from datetime import datetime
from pgvector.sqlalchemy import Vector


Base = declarative_base()


class JobInsight(Base):
    __tablename__ = "job_insights"

    id = Column(Integer, primary_key=True)

    source = Column(String(100))

    title = Column(String(500))

    content = Column(Text)

    skills = Column(JSON)

    experience_level = Column(String(100))

    job_type = Column(String(100))

    salary_range = Column(String(200))

    summary = Column(Text)

    url = Column(String(1000), unique=True)

    scraped_at = Column(DateTime, default=datetime.utcnow)

    location = Column(String(200))

    embedding = Column(Vector(384))

    source_type = Column(String(50))
