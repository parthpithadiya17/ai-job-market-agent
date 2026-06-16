from collections import Counter
from app.db.models import JobInsight
from datetime import datetime, timedelta


def get_skill_trends(db, days=30):

    cutoff = datetime.utcnow() - timedelta(days=days)

    jobs = db.query(JobInsight).filter(JobInsight.scraped_at >= cutoff).all()

    skill_counter = Counter()

    for job in jobs:
        if not job.skills:
            continue

        normalized = [skill.strip().title() for skill in job.skills]
        skill_counter.update(normalized)

    return {"total_jobs": len(jobs), "skill_trends": dict(skill_counter.most_common())}


def get_experience_trends(db, days=30):
    cutoff = datetime.utcnow() - timedelta(days=days)

    jobs = db.query(JobInsight).filter(JobInsight.scraped_at >= cutoff).all()

    experience_counter = Counter()

    for job in jobs:
        if not job.experience_level:
            continue

        experience = job.experience_level.strip().title()

        experience_counter.update([experience])

    return {
        "total_jobs": len(jobs),
        "experience_trends": dict(experience_counter.most_common()),
    }


def get_job_trends(db):

    jobs = db.query(JobInsight).all()

    title_counter = Counter()

    for job in jobs:
        if not job.title:
            continue

        title_counter.update([job.title])

    return {"job_trends": dict(title_counter.most_common(10))}


def get_location_trends(db, days=30):

    cutoff = datetime.utcnow() - timedelta(days=days)

    jobs = db.query(JobInsight).filter(JobInsight.scraped_at >= cutoff).all()

    counter = Counter()

    for job in jobs:
        if not job.location:
            continue

        counter.update([job.location])

    return {"total_jobs": len(jobs), "location_trends": dict(counter.most_common())}


def get_salary_trends(db, days=30):

    cutoff = datetime.utcnow() - timedelta(days=days)

    jobs = db.query(JobInsight).filter(JobInsight.scraped_at >= cutoff).all()

    salaries = []

    for job in jobs:
        if job.salary_range:
            salaries.append(job.salary_range)

    return {"total_jobs": len(jobs), "salary_samples": salaries[:50]}


def get_job_title_trends(db, days=30):

    cutoff = datetime.utcnow() - timedelta(days=days)

    jobs = db.query(JobInsight).filter(JobInsight.scraped_at >= cutoff).all()

    counter = Counter()

    for job in jobs:
        if not job.title:
            continue

        title = job.title.strip()

        counter.update([title])

    return {"total_jobs": len(jobs), "job_trends": dict(counter.most_common(20))}
