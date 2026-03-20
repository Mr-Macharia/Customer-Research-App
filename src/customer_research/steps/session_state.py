from agno.workflow.types import StepInput, StepOutput
from datetime import datetime
from customer_research.steps.state_access import get_session_state


def set_session_state_step(step_input: StepInput) -> StepOutput:
    """
    Initialize session state for customer research workflow
    """
    customer_query = str(step_input.input)
    session_state = get_session_state(step_input)

    # Initialize comprehensive session state structure
    if "customer_research" not in session_state:
        session_state["customer_research"] = {
            "workflow_id": f"research_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "customer_query": str(customer_query),
            "research_phases": {
                "profile": {"status": "pending", "findings": []},
                "business_goals": {"status": "pending", "findings": []},
                "web_intelligence": {"status": "pending", "findings": []},
            },
            "consolidated_insights": [],
            "recommendations": [],
            "research_metadata": {
                "started_at": datetime.now().isoformat(),
                "total_research_steps": 0,
                "completed_steps": 0,
            },
        }

        # Set workflow configuration
        session_state["workflow_config"] = {
            "research_depth": "comprehensive",
            "focus_areas": ["customer_profile", "business_goals", "web_intelligence"],
            "output_format": "detailed_report",
            "created_by": "customer_research_team",
        }

    # Set research preferences
    session_state["research_preferences"] = {
        "analysis_style": "data_driven",
        "recommendation_type": "actionable_tasks",
        "reporting_level": "executive_summary",
    }

    session_state["customer_research"]["research_metadata"]["total_research_steps"] += 1

    return StepOutput(
        content=f"""
        ## Customer Research Session Initialized

        **Research Query:** {customer_query}
        **Workflow ID:** {session_state["customer_research"]["workflow_id"]}
        **Research Phases:** {len(session_state["customer_research"]["research_phases"])} phases planned

        **Session Configuration:**
        - Research Depth: {session_state["workflow_config"]["research_depth"]}
        - Focus Areas: {", ".join(session_state["workflow_config"]["focus_areas"])}
        - Analysis Style: {session_state["research_preferences"]["analysis_style"]}

        Session state has been initialized and is ready for comprehensive customer research.
        """.strip()
    )
