import re
import PyPDF2


def extract_text(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def extract_name(text):
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    if lines:
        return lines[0]

    return "Unknown"


def extract_email(text):
    match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    return match.group(0) if match else "Not Found"


def extract_phone(text):
    match = re.search(
        r"(?:\+91[-\s]?)?[6-9]\d{9}",
        text
    )

    return match.group(0) if match else "Not Found"


def extract_skills(text):
    common_skills = [
        "Python", "Java", "C", "C++", "SQL",
        "HTML", "CSS", "JavaScript", "React",
        "Node.js", "Flask", "Django", "Streamlit",
        "TensorFlow", "PyTorch", "Machine Learning",
        "Deep Learning", "Artificial Intelligence",
        "Data Science", "Git", "GitHub", "Docker",
        "AWS", "Azure", "MongoDB", "MySQL",
        "PostgreSQL", "Power BI", "Excel"
    ]

    text_lower = text.lower()

    return [
        skill for skill in common_skills
        if skill.lower() in text_lower
    ]