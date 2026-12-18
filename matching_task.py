
from crewai import Task
from agent.matching_agent import matching_agent

matching_task = Task(

    description="""
    Compare the {job_description} with the
    {resume_text}.

    Analyze the following:

    1. Matching Technical Skills
    2. Missing Technical Skills
    3. Matching Programming Languages
    4. Educational Qualification Match
    5. Experience Match
    6. Project Relevance
    7. Candidate Strengths
    8. Candidate Skill Gaps
    9. Overall Match Score
    10. Matching Recommendation

    Instructions:

    - Compare only the available JD and resume information.
    - Do not invent candidate qualifications.
    - Separate required skills from preferred skills.
    - Do not treat internship experience as full-time experience.
    - Explain the reasons behind the match score.
    - Do not make decisions based on personal or sensitive traits.
    """,

    expected_output="""
    Generate a structured candidate matching report in JSON.

    Include:

    - Matching skills
    - Missing skills
    - Education match
    - Experience match
    - Project relevance
    - Candidate strengths
    - Skill gaps
    - Overall match score (0-100)
    - Matching recommendation

    Explain how the score was calculated.
    Do not include information that is not supported
    by the JD or resume.
    """,

    agent=matching_agent
)
