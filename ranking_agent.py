
from Crewai import Agent, LLM
llm=LLM(
    model="groq/openai/gpt-oss-20b",
    temperature=0.1
)
# Create Candidate Ranking Agent
ranking_agent = Agent(

    role="Candidate Ranking Specialist",

    goal=(
        "Rank candidates based on their job matching "
        "scores, required skills, qualifications, "
        "experience and project relevance."
    ),

    backstory=(
        "You are an expert recruitment ranking specialist. "
        "You evaluate candidate matching reports and "
        "prepare an organized ranking list. "
        "You prioritize job-related qualifications and "
        "provide transparent explanations for each ranking."
    ),

    llm=llm,

    verbose=True,
)
