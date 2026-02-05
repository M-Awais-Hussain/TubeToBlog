from crewai import Crew, Process
from agents import blog_writer, blog_researcher
from tasks import research_task, write_task

# forming the tech-focused crew with some enchanced configurations
crew = Crew(
    agents= [blog_researcher, blog_writer],
    tasks= [research_task, write_task],
    process= Process.sequential,
    memory= True,
    cache= True,
    max_rpm= 100,
    share_crew= True
)

## Start the task execution process with enchanced feedback
result= crew.kickoff(input= {'topic': 'Agentic AI With Autogen'})
print(result)