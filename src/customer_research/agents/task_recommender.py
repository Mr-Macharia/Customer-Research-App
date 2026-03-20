from agno.agent import Agent
from customer_research.config.settings import memory_db, llm
from customer_research.utils.prompts import task_recommender_instructions


task_recommender_agent = Agent(
    name="Task Recommender Agent",
    model=llm,
    instructions=task_recommender_instructions,
    db=memory_db
)