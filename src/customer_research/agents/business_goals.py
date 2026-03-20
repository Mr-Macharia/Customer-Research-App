from agno.agent import Agent
from customer_research.models.research import BusinessGoalsResearch
from customer_research.config.settings import memory_db, llm, web_search_tool, hacker_news_tool
from customer_research.utils.prompts import business_goals_instructions


business_goals_agent = Agent(
    name="Business Goals Research Agent",
    model=llm,
    tools=[web_search_tool, hacker_news_tool],
    output_schema=BusinessGoalsResearch,
    instructions=business_goals_instructions,
    db=memory_db
)

if __name__ == "__main__":
    # Example usage
    research_input = "What are the key business goals for a SaaS company in 2024?"
    result = business_goals_agent.run(research_input)
    print(result)