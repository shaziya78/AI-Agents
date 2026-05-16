from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
# Imports Wikipedia search capability — not used yet, just brought in.
# Imports DuckDuckGo — a search engine the AI can use to look things up on the web (like Googling something).
from langchain_community.tools import DuckDuckGoSearchRun
# Imports Tool — a wrapper that packages any function into something the AI agent can understand and use.
from langchain_core.tools import Tool
from datetime import datetime

search=DuckDuckGoSearchRun()
search_tool=Tool(
    name="search",
    func=search.run,
    description="Search the web for information",
)