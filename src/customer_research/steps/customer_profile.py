from agno.workflow.types import StepInput, StepOutput
from agno.run.workflow import WorkflowRunOutputEvent
from datetime import datetime
from typing import Any, AsyncIterator, Union
from customer_research.agents.customer_profile import customer_profile_agent
from customer_research.steps.state_access import get_session_state
from customer_research.utils.prompt_templates import build_customer_profile_prompt


async def customer_profile_research_step(
    step_input: StepInput,
) -> AsyncIterator[Union[WorkflowRunOutputEvent, StepOutput, Any]]:
    """
    Conduct customer profile research with session state tracking
    """
    customer_query = str(step_input.input)
    previous_content = step_input.previous_step_content
    session_state = get_session_state(step_input)

    # Update session state
    session_state["customer_research"]["research_phases"]["profile"]["status"] = (
        "in_progress"
    )

    research_prompt = build_customer_profile_prompt(
        customer_query=customer_query,
        workflow_id=session_state["customer_research"]["workflow_id"],
        previous_content=previous_content,
    )

    try:
        research_result_iterator = customer_profile_agent.arun(
            research_prompt, stream=True, stream_events=True
        )

        async for event in research_result_iterator:
            yield event

        # Get the actual response after streaming
        research_result = customer_profile_agent.get_last_run_output()
        research_content = getattr(research_result, "content", None)
        if research_content is None:
            raise RuntimeError("Customer profile research returned no content.")

        # Store findings in session state with structured data
        findings = {
            "research_type": "customer_profile",
            "timestamp": datetime.now().isoformat(),
            "structured_data": research_content,
            "success": True,
        }

        session_state["customer_research"]["research_phases"]["profile"][
            "findings"
        ].append(findings)
        session_state["customer_research"]["research_phases"]["profile"]["status"] = (
            "completed"
        )
        session_state["customer_research"]["research_metadata"]["completed_steps"] += 1

        # Return the structured Pydantic data directly
        yield StepOutput(content=research_content, success=True)

    except Exception as e:
        session_state["customer_research"]["research_phases"]["profile"]["status"] = (
            "failed"
        )
        yield StepOutput(
            content=f"Customer profile research failed: {str(e)}", success=False
        )
