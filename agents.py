from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from tools import yt_tool
from langchain_openai import ChatOpenAI
import os


# Create LLM instance
llm = ChatOpenAI(
    model="gpt-3.5-turbo",  # or "gpt-4o-mini", "gpt-4-turbo", etc.
    temperature=0.7,  # creativity level
    openai_api_key=os.getenv("OPENAI_API_KEY")
)

## Create a blog content researcher
blog_researcher = Agent(
    role= 'Blog Researcher from YouTube Videos',
    goal= 'Get the relevant video content for the topic{topic} from Yt channel',
    verbose= True,
    memory= True,
    backstory=(
        "Expert in understanding videos in AI Data Science, Machine Learning, Generative Ai and Agentic AI and providing suggestions"
    ),
    tools= [yt_tool],
    llm= llm,
    allow_delegation= True
)

## Creating a blog writer Agent with YT tool
blog_writer= Agent(
    role= 'Writer',
    goal= 'Narrate compelling tech stories about the video {topic} from YT channel',
    verbose= True,
    memory= True,
    backstory= (
        "Witha flair for simplifting complex topics, you craft"
        "engaging narrative that captive and educate, bringing new"
        "discoveries to light in an accessible manner."
    ),
    tools= [yt_tool],
    llm= llm,
    allow_delegation= False
)