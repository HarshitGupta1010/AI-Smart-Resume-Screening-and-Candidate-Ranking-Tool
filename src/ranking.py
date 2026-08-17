def get_required_skills(job_description):

    common_skills = [
        "Python",
        "Java",
        "C",
        "C++",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Node.js",
        "Flask",
        "Django",
        "Streamlit",
        "TensorFlow",
        "PyTorch",
        "Machine Learning",
        "Deep Learning",
        "Artificial Intelligence",
        "Data Science",
        "Git",
        "GitHub",
        "Docker",
        "AWS",
        "Azure",
        "MongoDB",
        "MySQL",
        "PostgreSQL",
        "Power BI",
        "Excel"
    ]

    job_text = job_description.lower()

    return [
        skill
        for skill in common_skills
        if skill.lower() in job_text
    ]


def matching_skills(skills, job_description):

    required = get_required_skills(job_description)

    return [
        skill
        for skill in skills
        if any(skill.lower() == req.lower() for req in required)
    ]


def missing_skills(skills, job_description):

    required = get_required_skills(job_description)

    matched = matching_skills(skills, job_description)

    return [
        skill
        for skill in required
        if skill not in matched
    ]


def calculate_score(skills, job_description):

    required = get_required_skills(job_description)

    if not required:
        return 0

    matched = matching_skills(skills, job_description)

    score = (len(matched) / len(required)) * 100

    return round(score)