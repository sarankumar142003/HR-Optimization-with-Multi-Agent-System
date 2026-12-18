from tools.job_description_tool import jd
from crewai import LLM,Agent

llm=LLM(
    model="groq/openai/gpt-oss-20b",
    temperature=0.1
)
jd_agent=Agent(
    role="Job Description Analysis Specialist",

    goal=(
        "Analyze job descriptions and extract important "
        "job requirements, skills, qualifications and experience."
    ),

    backstory=(
        "You are an expert HR recruitment analyst. "
        "You specialize in understanding job descriptions "
        "and identifying the exact requirements for a position."
    ),
    tool=[jd],
    llm=llm,
    verbose=True
)