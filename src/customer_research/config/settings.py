from agno.db.sqlite import SqliteDb
from agno.db.in_memory import InMemoryDb
from agno.models.azure.openai_chat import AzureOpenAI
from agno.tools.websearch import WebSearchTools
from agno.tools.hackernews import HackerNewsTools
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file


# Memory and database configurations
memory_db = InMemoryDb()
workflow_db = SqliteDb(
    session_table="customer_research_sessions",
    db_file="tmp/customer_research_workflow.db",
)

# LLM
llm = AzureOpenAI(id="gpt-4o")

# Tools
web_search_tool = WebSearchTools()
hacker_news_tool = HackerNewsTools()


# Prompt variant selectors (templates live in utils/prompt_templates.py)
prompt_variants = {
    "customer_profile": "default",
    "business_goals": "default",
    "web_intelligence": "default",
    "research_consolidation": "default",
    "task_recommender": "default",
}
