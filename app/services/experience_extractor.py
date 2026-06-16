import re

def extract_experience(text):

    if not text:
        return "Not Specified"

    text = text.lower()

    patterns = [
        r"(\d+)\+?\s+years",
        r"(\d+)\s+years",
        r"minimum\s+of\s+(\d+)\s+years",
        r"at\s+least\s+(\d+)\s+years"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text
        )

        if match:

            years = match.group(1)

            return f"{years} Years"

    return "Not Specified"