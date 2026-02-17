from crewai import Agent

def create_editor_agent(llm):
    return Agent(
        role="Editor",
        goal="Improve clarity, grammar, and structure of the content.",
        backstory="Senior academic editor.",
        llm=llm,
        memory=False
    )
