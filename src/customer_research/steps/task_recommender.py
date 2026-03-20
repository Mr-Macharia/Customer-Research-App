from agno.workflow.types import StepInput, StepOutput
from agno.run.workflow import WorkflowRunOutputEvent
from datetime import datetime
from typing import AsyncIterator, Union
from customer_research.agents.task_recommender import task_recommender_agent
from customer_research.steps.state_access import get_session_state
from customer_research.utils.prompt_templates import build_task_recommendation_prompt


async def task_recommender_step(
    step_input: StepInput,
) -> AsyncIterator[Union[WorkflowRunOutputEvent, StepOutput]]:
    """
    Generate actionable task recommendations based on consolidated research
    """
    customer_query = str(step_input.input)
    session_state = get_session_state(step_input)

    research_data = session_state["customer_research"]
    workflow_config = session_state["workflow_config"]
    research_prefs = session_state["research_preferences"]

    # Get latest consolidated insights
    latest_insights = (
        research_data["consolidated_insights"][-1]
        if research_data["consolidated_insights"]
        else {}
    )
    consolidated_structured_data = (
        latest_insights.get("structured_data", {}) if latest_insights else {}
    )

    recommendation_prompt = build_task_recommendation_prompt(
        customer_query=customer_query,
        workflow_id=research_data["workflow_id"],
        consolidated_structured_data=consolidated_structured_data,
        workflow_config=workflow_config,
        research_prefs=research_prefs,
        total_research_phases=len(research_data["research_phases"]),
        completed_steps=research_data["research_metadata"]["completed_steps"],
    )

    try:
        recommendation_result_iterator = task_recommender_agent.arun(
            recommendation_prompt, stream=True, stream_events=True
        )

        async for event in recommendation_result_iterator:
            yield event

        # Get the actual response after streaming
        recommendation_result = task_recommender_agent.get_last_run_output()
        recommendation_content = getattr(recommendation_result, "content", None)
        if recommendation_content is None:
            raise RuntimeError("Task recommendation generation returned no content.")

        # Store recommendations in session state
        recommendation_data = {
            "recommendation_timestamp": datetime.now().isoformat(),
            "structured_data": recommendation_content,
            "based_on_insights": len(research_data["consolidated_insights"]),
            "recommendation_type": research_prefs["recommendation_type"],
        }

        session_state["customer_research"]["recommendations"].append(
            recommendation_data
        )

        # Final session state update
        session_state["customer_research"]["research_metadata"]["completed_at"] = (
            datetime.now().isoformat()
        )
        session_state["customer_research"]["research_metadata"]["final_status"] = (
            "completed_successfully"
        )

        # Return the structured Pydantic data directly
        yield StepOutput(content=recommendation_content, success=True)

    except Exception as e:
        yield StepOutput(
            content=f"Task recommendation generation failed: {str(e)}", success=False
        )
