from crewai.tools import tool

@tool("job_description_tool")
def jd(job_description:str):
    """
    Analyze the given job description.

    Extract the required technical skills,
    experience, educational qualifications,
    and job responsibilities.

    Args:
        jd_text: Complete job description text.

    Returns:
        A structured summary of job requirements.
    """
    return f""" 
            Analyze the following job description:

    {job_description}

    Extract:

    1. Job Title
    2. Required technical skills
    3. Required experience
    4. Educational qualifications
    5. Job responsibilities
    6. Preferred skills
    """