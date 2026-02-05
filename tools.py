import os
from dotenv import load_dotenv
from crewai_tools import YoutubeChannelSearchTool

# Load API key from .env file
load_dotenv()

# Create YouTube tool
yt_tool = YoutubeChannelSearchTool(
    youtube_channel_handle='@freecodecamp'
)
