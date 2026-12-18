
from crewai import Task
from agent.ranking_agent import ranking_agent

ranking_task = Task(

    description="""
    Analyze all candidate matching reports provided below.

    Job Description:
    {job_description}

    Candidate Matching Reports:
    {candidate_reports}

    Perform the following activities:

    1. Identify every candidate.
    2. Read the matching score given by the Candidate Matching Agent.
    3. Compare candidates using their matching scores.
    4. Review matched technical skills.
    5. Identify missing skills.
    6. Consider relevant education, projects and experience.
    7. Rank all candidates from highest to lowest matching score.
    8. Explain the reason for each ranking.

    Important Instructions:

    - Use the actual matching scores provided.
    - Do not invent or change matching scores.
    - Do not omit any candidate.
    - Do not use sensitive personal characteristics.
    - If a matching score is missing, report it as unavailable.
    - Give the highest rank to the candidate with the highest score.
    """,

    expected_output="""
    Return structured JSON containing:

    {
        "ranked_candidates": [
            {
                "candidate_name": "Resume.pdf",
                "matching_score": 90,
                "ranking_position": 1,
                "matching_skills": [],
                "skill_gaps": [],
                "ranking_explanation": "",
                "final_recommendation": ""
            }
        ]
    }

    Sort candidates from highest to lowest matching score.
    Include every candidate.
    """,

    agent=ranking_agent
)
