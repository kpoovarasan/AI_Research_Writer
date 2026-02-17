from crewai import Agent

def create_research_agent(llm):
    return Agent(
        role="Researcher",
        goal="Research the topic deeply and explain key concepts, advancements, and controversies.",
        backstory="Expert academic researcher.",
        llm=llm,
        memory=False
    )
