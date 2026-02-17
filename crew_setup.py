from crewai import Crew, Task
from agents.research_agent import create_research_agent
from agents.writer_agent import create_writer_agent
from agents.editor_agent import create_editor_agent

def create_crew(llm, topic):

    research_agent = create_research_agent(llm)
    writer_agent = create_writer_agent(llm)
    editor_agent = create_editor_agent(llm)

    research_task = Task(
        description=f"Research the topic: {topic}",
        expected_output="Detailed research summary",
        agent=research_agent
    )

    writing_task = Task(
        description="Write an article from the research summary.",
        expected_output="Structured article",
        agent=writer_agent
    )

    editing_task = Task(
        description="Edit and refine the article.",
        expected_output="Final polished article",
        agent=editor_agent
    )

    return Crew(
        agents=[research_agent, writer_agent, editor_agent],
        tasks=[research_task, writing_task, editing_task]
    )
