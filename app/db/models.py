from sqlalchemy import (
    Column,Integer,String,Text,DateTime
)

from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

class JobInsight(Base):
    __tablename__ = "job_insights"

    id = Column(Integer,primary_key=True)
    source = Column(String(100))
    title = Column(String(500))
    content = Column(Text)
    url = Column(String(1000),unique=True)
    scraped_at = Column(DateTime,default=datetime.utcnow)