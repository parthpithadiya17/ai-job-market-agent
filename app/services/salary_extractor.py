import re


def extract_salary(text):

    if not text:
        return None

    patterns = [
        r"₹\s?\d[\d,]*(?:\s*-\s*₹\s?\d[\d,]*)?",
        r"Rs\.?\s?\d[\d,]*(?:\s*-\s*Rs\.?\s?\d[\d,]*)?",
        r"INR\s?\d[\d,]*(?:\s*-\s*INR\s?\d[\d,]*)?",
        r"\$\d[\d,]*(?:\s*-\s*\$\d[\d,]*)?",
        r"€\d[\d,]*(?:\s*-\s*€\d[\d,]*)?",
        r"£\d[\d,]*(?:\s*-\s*£\d[\d,]*)?",
        r"\d+\s*€\/hour",
        r"\d+\s*\$\/hour",
    ]

    for pattern in patterns:
        match = re.search(pattern, text)

        if match:
            return match.group()

    return None
