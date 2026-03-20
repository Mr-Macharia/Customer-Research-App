from agno.team import Team
from customer_research.agents.customer_profile import customer_profile_agent
from customer_research.agents.business_goals import business_goals_agent
from customer_research.agents.web_intelligence import web_intelligence_agent
from customer_research.models.research import ConsolidatedResearch
from customer_research.config.settings import memory_db, llm
from customer_research.utils.prompts import research_consolidation_instructions


research_consolidation_team = Team(
    name="Research Consolidation Team",
    model=llm,
    members=[customer_profile_agent, business_goals_agent, web_intelligence_agent],
    output_schema=ConsolidatedResearch,
    instructions=research_consolidation_instructions,
    db=memory_db
)