def detect_query_type(question):

    q = question.lower()

    # --------------------------------
    # Skill Trends
    # --------------------------------

    if any(
        phrase in q
        for phrase in [
            "skill trends",
            "skills trend",
            "trending skills",
            "top skills",
            "most demanded skills",
            "in demand skills",
            "ai skills",
            "skills are companies hiring for",
            "what skills are companies hiring for",
            "what skills are trending",
        ]
    ):
        return "skill_trend"

    # --------------------------------
    # Job Trends
    # --------------------------------

    if any(
        phrase in q
        for phrase in [
            "trending jobs",
            "trending job",
            "job trends",
            "job trend",
            "top jobs",
            "popular jobs",
            "most demanded jobs",
            "most demanded roles",
            "top roles",
            "what jobs are trending",
            "which jobs are trending",
            "current market jobs",
        ]
    ):
        return "job_trend"

    # --------------------------------
    # Location Trends
    # --------------------------------

    if any(
        phrase in q
        for phrase in [
            "top locations",
            "hiring locations",
            "which city",
            "which cities",
            "where are jobs",
            "where companies hiring",
            "location trends",
        ]
    ):
        return "location_trend"

    # --------------------------------
    # Experience Trends
    # --------------------------------

    if any(
        phrase in q
        for phrase in [
            "experience trend",
            "experience trends",
            "experience level",
            "years experience",
            "junior jobs",
            "senior jobs",
            "entry level jobs",
        ]
    ):
        return "experience_trend"

    # --------------------------------
    # Salary Trends
    # --------------------------------

    if any(
        phrase in q
        for phrase in [
            "salary trend",
            "salary trends",
            "highest paying jobs",
            "highest salary",
            "compensation",
            "paying jobs",
        ]
    ):
        return "salary_trend"

    # Default

    return "rag"
