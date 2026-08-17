import os
from dotenv import load_dotenv
from groq import Groq


load_dotenv()


def analyze_resume(resume_text, job_description):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return (
            "Groq API key not found. Add GROQ_API_KEY=your_api_key to a .env file "
            "in the project root and restart the app."
        )

    client = Groq(api_key=api_key)

    prompt = f"""
You are an AI resume screening assistant.

Analyze the following resume against the given job description.

JOB DESCRIPTION:
{job_description}

RESUME:
{resume_text}

Provide:

1. Candidate suitability
2. Important matching skills
3. Missing skills
4. Relevant experience
5. Strengths
6. Areas for improvement
7. Overall recommendation

Keep the explanation clear and professional.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content