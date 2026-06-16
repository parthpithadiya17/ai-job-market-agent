LOCATIONS = [

    "Remote",

    "India",
    "Bangalore",
    "Mumbai",
    "Delhi",
    "Pune",
    "Hyderabad",
    "Chennai",

    "USA",
    "Canada",
    "Germany",
    "France",
    "Spain",
    "UK",
    "Australia"
]


def extract_location(text):

    if not text:
        return "Unknown"

    text = text.lower()

    for location in LOCATIONS:

        if location.lower() in text:

            return location

    return "Unknown"