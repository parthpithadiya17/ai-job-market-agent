from datetime import datetime, timedelta

from sklearn.metrics.pairwise import cosine_similarity

from app.db.models import JobInsight
from app.services.embedding_service import (
    generate_embedding
)


def retrieve_jobs_by_date(
    db,
    query,
    days=7,
    top_k=5
):

    cutoff = (
        datetime.utcnow()- timedelta(days=days)
    )

    jobs = (
        db.query(JobInsight)
        .filter(
            JobInsight.scraped_at >= cutoff
        )
        .all()
    )

    query_embedding = generate_embedding(
        query
    )

    scored_jobs = []

    for job in jobs:

        if not job.embedding:
            continue

        score = cosine_similarity(
            [query_embedding],
            [job.embedding]
        )[0][0]

        scored_jobs.append(
            (
                score,
                job
            )
        )

    scored_jobs.sort(
        reverse=True,
        key=lambda x: x[0]
    )

    return scored_jobs[:top_k]