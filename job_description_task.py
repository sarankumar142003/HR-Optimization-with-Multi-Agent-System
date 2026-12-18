
from crewai import Task
from agent.job_description_agent import jd_agent

# Create JD Analysis Task
jd_task = Task(

    description="""
    Analyze the given Job Description using the
    {job_description}.

    Extract the following important information:

    1. Job Title
    2. Required technical skills
    3. Required experience
    4. Educational qualifications
    5. Job responsibilities
    6. Preferred skills

    Important Instructions:

    - Extract only information available in the JD.
    - Do not invent missing information.
    - If information is missing, return "Not Mentioned".
    - Separate mandatory skills from preferred skills.
    """,

    expected_output="""
    Return a valid JSON object containing all 12 categories.

    The JSON must include:
    - Job title and company name
    - Required and preferred skills
    - Experience and qualifications
    - Responsibilities

    Do not include explanations outside the JSON.
    """,

    agent=jd_agent
)
