from collections import Counter
from app.db.models import JobInsight


def get_source_trends(db):

    jobs = db.query(JobInsight).all()

    source_counter = Counter()

    for job in jobs:

        if not job.source:
            continue

        source_counter.update(
            [job.source]
        )

    return {
        "source_trends": dict(
            source_counter.most_common()
        )
    }