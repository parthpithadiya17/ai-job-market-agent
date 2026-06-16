def extract_days(question):

    question = question.lower()

    if "today" in question:
        return 1

    if "week" in question:
        return 7

    if "month" in question:
        return 30

    if "14 days" in question:
        return 14

    return None