from agno.agent import Agent
from customer_research.models.research import CustomerProfileResearch
from customer_research.config.settings import memory_db, llm, web_search_tool
from customer_research.utils.prompts import customer_profile_instructions

customer_profile_agent = Agent(
    name="Customer Profile Research Agent",
    model=llm,
    tools=[web_search_tool],
    output_schema=CustomerProfileResearch,
    instructions=customer_profile_instructions,
    db=memory_db
)