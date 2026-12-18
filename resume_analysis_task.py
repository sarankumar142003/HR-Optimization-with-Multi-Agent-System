from crewai.task import Task
from agent.resume_analysis_agent import resume_agent

resume_task = Task(

    description="""
      Analyze the candidate resume provided through the
    {resume_text}.

    Extract the following 12 categories:

    1. Personal Details:
       Name, email, phone, location.

    2. Educational Qualifications:
       Degree, specialization, university, graduation year.

    3. Technical Skills:
       Technical skills mentioned in the resume.

    4. Programming Languages:
       Python, Java, C, C++, etc.

    5. Projects:
       Project name, description and technologies used.

    6. Internship Experience:
       Company, role and duration.

    7. Work Experience:
       Company, designation and duration.

    8. Certifications:
        Certification name and provider.

    9. Achievements:
        Awards and accomplishments.

    10. Total Experience:
        Fresher or experienced and years of experience.

    Do not invent information.
    If information is missing, return "Not Mentioned".
    """,

    expected_output="""
    Return a valid JSON candidate profile containing
    all 12 categories.

    Ensure the JSON is properly structured and does
    not contain explanations outside the JSON.
    """,

    agent=resume_agent
)
