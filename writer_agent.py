from crewai import Agent

def create_writer_agent(llm):
    return Agent(
        role="Writer",
        goal="Write structured and engaging content based on research.",
        backstory="Professional content writer.",
        llm=llm,
        memory=False
    )
