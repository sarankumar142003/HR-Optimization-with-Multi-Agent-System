
from crewai import Task
from agent.interview_agent import interview_agent

# Create Interview Question Generation Task
interview_task = Task(

    description="""
    Generate interview questions using the {job_description}
    and {resume_text}.

    Generate the following categories:

    1. Technical Interview Questions
    2. Programming Questions
    3. Python Questions
    4. SQL Questions
    5. AI/ML Questions
    6. Generative AI Questions
    7. RAG and LLM Questions
    8. Project-Based Questions
    9. Candidate Experience Questions
    10. HR Interview Questions

    Instructions:

    - Generate questions relevant to the job role.
    - Consider the candidate's actual skills.
    - Focus on missing or weak skills where relevant.
    - Include questions based on candidate projects.
    - Avoid questions unrelated to the job description.
    - Do not assume experience that is not mentioned.
    """,

    expected_output="""
    Generate a structured interview question report.

    Include:

    1. Technical Questions
    2. Programming Questions
    3. AI/ML Questions
    4. Generative AI Questions
    5. Project-Based Questions
    6. Experience Questions
    7. HR Questions

    Provide an expected answer or evaluation points
    for each question.
    """,

    agent=interview_agent
)
