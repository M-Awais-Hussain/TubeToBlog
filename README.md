# 📝 Blog Generator of YouTube Channel with CrewAI

An AI-powered blog content generator that leverages **CrewAI** and **YouTube** to automatically research and write blog posts on tech topics.

## 🚀 Features

- **YouTube Research** - Automatically searches and extracts content from YouTube channels
- **AI-Powered Writing** - Uses GPT-3.5-turbo to generate engaging blog content
- **Multi-Agent System** - Employs specialized AI agents for research and writing
- **Memory & Caching** - Optimized performance with built-in memory and caching

## 🏗️ Architecture

### Agents

| Agent | Role | Description |
|-------|------|-------------|
| **Blog Researcher** | YouTube Research | Finds and analyzes relevant video content for the given topic |
| **Blog Writer** | Content Creation | Crafts compelling narratives and blog posts from research |

### Tasks

1. **Research Task** - Identifies videos and gathers detailed information from the YouTube channel
2. **Write Task** - Summarizes video content and creates a blog post (outputs to `new-blog-post.md`)

## 📁 Project Structure

```
Blog Generator/
├── agents.py      # AI agent definitions
├── tasks.py       # Task configurations
├── tools.py       # YouTube search tool setup
├── crew.py        # Crew orchestration and execution
├── api.py         # Environment configuration helper
├── .env           # Environment variables (API keys)
└── db/            # Local database for caching
```

## 🛠️ Tech Stack

- **CrewAI** - Multi-agent orchestration framework
- **LangChain OpenAI** - LLM integration
- **CrewAI Tools** - YouTube channel search capabilities
- **Python-dotenv** - Environment variable management

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   cd "Blog Generator"
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv myenv
   myenv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install crewai crewai-tools langchain-openai python-dotenv
   ```

4. **Configure environment variables**
   
   Create a `.env` file:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## 🚀 Usage

Run the blog generator:

```bash
python crew.py
```

The crew will:
1. Research the specified topic from YouTube
2. Generate a blog post
3. Save output to `new-blog-post.md`

### Customize the Topic

Edit `crew.py` to change the topic:

```python
result = crew.kickoff(input={'topic': 'Your Topic Here'})
```

## 📺 Default YouTube Channel

The tool is configured to search content from **[@krishnaik06](https://www.youtube.com/@krishnaik06)** - a popular AI/ML education channel. 

To change the channel, update `tools.py`:

```python
yt_tool = YoutubeChannelSearchTool(
    youtube_channel_handle='@your_channel'
)
```

## 📄 License

This project is open-source and available for educational purposes.
