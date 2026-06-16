from app.db.models import JobInsight
from app.services.embedding_service import generate_embedding


def retrieve_jobs(db, query, top_k=5):

    query_embedding = generate_embedding(query)

    rows = (
        db.query(
            JobInsight,
            JobInsight.embedding.cosine_distance(query_embedding).label("distance"),
        )
        .order_by("distance")
        .limit(top_k)
        .all()
    )

    return [(1 - distance, job) for job, distance in rows]
