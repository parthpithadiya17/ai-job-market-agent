COMMON_SKILLS = [
    "Python",
    "FastAPI",
    "Django",
    "Flask",
    "Docker",
    "Kubernetes",
    "PostgreSQL",
    "MySQL",
    "Redis",
    "AWS",
    "Azure",
    "GCP",
    "Machine Learning",
    "Deep Learning",
    "LLM",
    "LangChain",
    "LangGraph",
    "n8n",
    "CrewAI",
    "Git",
    "Linux",
    "JavaScript",
    "TypeScript",
    "React",
    "Node.js",
    "REST API",
    "GraphQL",
    "TensorFlow",
    "PyTorch",
    "Pandas",
    "NumPy"
]


def extract_skills(text: str):

    found_skills = []

    text = text.lower()

    for skill in COMMON_SKILLS:

        if skill.lower() in text:
            found_skills.append(skill)

    return list(set(found_skills))