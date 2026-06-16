import feedparser

JOB_FEEDS = [
    {
        "name": "RemoteOK AI",
        "url": "https://remoteok.com/remote-ai-jobs.rss"
    },
    {
        "name": "RemoteOK Python",
        "url": "https://remoteok.com/remote-python-jobs.rss"
    },
    {
        "name": "RemoteOK Developer",
        "url": "https://remoteok.com/remote-dev-jobs.rss"
    }
]


def collect_jobs():

    jobs = []

    for source in JOB_FEEDS:

        feed = feedparser.parse(
            source["url"]
        )

        for entry in feed.entries:

            jobs.append(
                {
                    "source": source["name"],
                    "source_type": "job",
                    "title": entry.get("title"),
                    "content": entry.get("summary", ""),
                    "url": entry.get("link")
                }
            )

    return jobs