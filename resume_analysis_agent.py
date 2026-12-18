from tools.resume_tool import resume
from crewai import LLM,Agent

llm=LLM(
    model="groq/openai/gpt-oss-20b",
    temperature=0.1
)
resume_agent=Agent(
      role="Resume Analysis Specialist",

    goal=(
        "Analyze candidate resumes and extract important "
        "information including education, technical skills, "
        "projects, internships and work experience."
    ),

    backstory=(
        "You are an experienced HR recruitment specialist. "
        "You analyze candidate resumes and create structured "
        "candidate profiles for recruitment decisions. "
        "You never invent missing candidate information."
    ),
    verbose=True,
    llm=llm,
    tool=[resume]
)