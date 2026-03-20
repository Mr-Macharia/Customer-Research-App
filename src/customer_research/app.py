from agno.os import AgentOS
from customer_research.workflows.customer_research import customer_research_workflow

agent_os = AgentOS(
    description="Customer Research Application for comprehensive customer insights",
    workflows=[customer_research_workflow],
)
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="customer_research:app", reload=True)