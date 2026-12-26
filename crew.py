from ranking_agent import ranking_agent
from interview_agent import interview_agent
from job_description_agent import jd_agent
from matching_agent import matching_agent
from resume_analysis_agent import resume_agent

from interview_task import interview_task
from job_description_task import jd_task 
from matching_task import matching_task
from ranking_task import ranking_task
from resume_analysis_task import resume_task

from crewai import Crew,Process

crew1 =Crew(
    agents=[jd_agent,resume_agent,matching_agent,interview_agent],
    tasks=[jd_task,resume_task,matching_task,interview_task],
    verbose=True,
    process=Process.sequential,
)

# ranking function
def rank_all_candidates(job_description, candidate_reports):

    ranking_crew = Crew(
        agents=[ranking_agent],
        tasks=[ranking_task],
        process=Process.sequential,
        verbose=True
    )

    result = ranking_crew.kickoff(
        inputs={
            "job_description": job_description,
            "candidate_reports": candidate_reports
        }
    )

    return result

jd_crew = Crew(
    agents=[jd_agent],
    tasks=[jd_task],
    verbose=True,
    process=Process.sequential
)
