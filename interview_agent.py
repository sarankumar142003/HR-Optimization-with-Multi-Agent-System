
from crewai import Agent, LLM

llm=LLM(
    model="groq/openai/gpt-oss-20b",
    temperature=0.1
)
# Create Interview Question Generation Agent
interview_agent = Agent(

    role="Interview Question Generation Specialist",

    goal=(
        "Generate relevant technical, coding, project-based "
        "and HR interview questions based on job requirements "
        "and candidate profiles."
    ),

    backstory=(
        "You are an experienced technical interviewer and "
        "HR specialist. You understand job requirements and "
        "candidate skills. You prepare personalized interview "
        "questions to evaluate candidate knowledge, practical "
        "experience and problem-solving abilities."
    ),

    llm=llm,

    verbose=True,
)
