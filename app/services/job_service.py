from app.db.models import JobInsight
from app.services.embedding_service import generate_embedding
from app.services.skills_extractor import extract_skills
from app.services.experience_extractor import extract_experience
from app.services.salary_extractor import extract_salary
from app.services.location_extractor import extract_location


def save_job_insight(db, job):
    try:
        existing = (db.query(JobInsight).filter(JobInsight.url == job["url"])).first()

        if existing:
            return False

        embedding_text = f"""
        {job["title"]}

        {job["content"]}
        """

        embedding = generate_embedding(embedding_text)
        skills = extract_skills(job["content"])

        experience = extract_experience(job["content"])

        salary = extract_salary(job["content"])

        location = extract_location(job["content"])

        insight = JobInsight(
            source=job["source"],
            title=job["title"],
            content=job["content"],
            url=job["url"],
            skills=skills,
            experience_level=experience,
            salary_range=salary,
            location=location,
            embedding=embedding,
        )

        db.add(insight)
        db.commit()

        return True
    except Exception as e:
        db.rollback()
        print("DATABASE ERROR")
        print(e)
        return False


def get_recent_jobs(db,limit):

    jobs = db.query(JobInsight).order_by(JobInsight.scraped_at.desc()).limit(50).all()

    return [
        {
            "id": job.id,
            "title": job.title,
            "source": job.source,
            "location": job.location,
            "experience": job.experience_level,
            "salary": job.salary_range,
            "skills": job.skills,
            "url": job.url,
        }
        for job in jobs
    ]


def search_jobs(db, query=""):
    jobs = db.query(JobInsight)

    if query:
        jobs = jobs.filter(JobInsight.title.ilike(f"%{query}%"))

    jobs = jobs.limit(50).all()

    return [
        {
            "title": job.title,
            "source": job.source,
            "skills": job.skills,
            "url": job.url,
            "scraped_at": job.scraped_at,
        }
        for job in jobs
    ]
