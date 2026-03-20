from agno.agent import Agent
from customer_research.models.research import WebIntelligenceResearch
from customer_research.config.settings import memory_db, llm, web_search_tool, hacker_news_tool
from customer_research.utils.prompts import web_intelligence_instructions


web_intelligence_agent = Agent(
    name="Web Intelligence Research Agent",
    model=llm,
    tools=[web_search_tool, hacker_news_tool],
    output_schema=WebIntelligenceResearch,
    instructions=web_intelligence_instructions,
    db=memory_db
)