from crewai import LLM,Agent
llm=LLM(
    model="groq/openai/gpt-oss-20b",
    temperature=0.1
)
matching_agent = Agent(

    role="Candidate Matching Specialist",

    goal=(
        "Compare candidate profiles with job requirements "
        "and identify the most relevant candidates based "
        "on skills, education, experience and projects."
    ),

    backstory=(
        "You are an expert recruitment analyst specializing "
        "in candidate-job matching. You compare job "
        "requirements with candidate profiles, identify "
        "matching skills, missing skills and experience gaps. "
        "You provide evidence-based and fair recommendations."
    ),

    llm=llm,

    verbose=True,
)
