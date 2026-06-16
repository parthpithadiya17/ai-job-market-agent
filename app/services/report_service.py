from app.services.trend_service import (
    get_skill_trends,
    get_job_title_trends
)


def generate_market_report(db):

    skills = get_skill_trends(db)

    jobs = get_job_title_trends(db)

    report = []

    report.append(
        "📈 DAILY AI JOB MARKET REPORT\n"
    )

    report.append(
        f"Total Jobs Analysed: {skills['total_jobs']}\n"
    )

    report.append(
        "\nTop Skills:\n"
    )

    for skill, count in list(
        skills["skill_trends"].items()
    )[:10]:

        report.append(
            f"• {skill}: {count}"
        )

    report.append(
        "\nTop Roles:\n"
    )

    for role, count in list(
        jobs["job_trends"].items()
    )[:10]:

        report.append(
            f"• {role}: {count}"
        )

    return "\n".join(report)