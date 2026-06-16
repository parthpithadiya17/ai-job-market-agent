from collections import Counter
from app.db.models import JobInsight


def get_dashboard_stats(db):

    jobs = db.query(JobInsight).all()

    total_jobs = len(jobs)

    jobs_with_skills = len([j for j in jobs if j.skills])

    skill_counter = Counter()
    source_counter = Counter()

    for job in jobs:
        source_counter.update([job.source])

        if job.skills:
            skill_counter.update(job.skills)

    top_skill = skill_counter.most_common(1)[0][0] if skill_counter else "N/A"

    top_source = source_counter.most_common(1)[0][0] if source_counter else "N/A"

    return {
        "total_jobs": total_jobs,
        "jobs_with_skills": jobs_with_skills,
        "top_skill": top_skill,
        "top_source": top_source,
    }
