from agno.workflow.types import StepInput, StepOutput
from agno.run.workflow import WorkflowRunOutputEvent
from datetime import datetime
from typing import AsyncIterator, Union
from customer_research.teams.research_consolidation import research_consolidation_team
from customer_research.steps.state_access import get_session_state
from customer_research.utils.prompt_templates import build_research_consolidation_prompt


async def customer_report_consolidation_step(
    step_input: StepInput,
) -> AsyncIterator[Union[WorkflowRunOutputEvent, StepOutput]]:
    """
    Consolidate all research findings into comprehensive customer report
    """
    customer_query = str(step_input.input)
    session_state = get_session_state(step_input)

    # Gather all research findings from session state
    research_data = session_state["customer_research"]

    # Compile research findings with structured data
    all_findings = []
    structured_summaries = {}
    for phase_name, phase_data in research_data["research_phases"].items():
        for finding in phase_data["findings"]:
            if "structured_data" in finding:
                # Include structured data summary
                all_findings.append(
                    {
                        "phase": phase_name,
                        "structured_data": finding["structured_data"],
                        "research_topic": finding.get("research_topic", "N/A"),
                        "confidence_score": finding.get("confidence_score", 0.0),
                        "timestamp": finding["timestamp"],
                    }
                )
                structured_summaries[phase_name] = finding["structured_data"]
            else:
                # Fallback for non-structured data
                all_findings.append(
                    {
                        "phase": phase_name,
                        "content": str(finding.get("content", ""))[:500],
                        "timestamp": finding["timestamp"],
                    }
                )

    consolidation_prompt = build_research_consolidation_prompt(
        customer_query=customer_query,
        workflow_id=research_data["workflow_id"],
        total_research_phases=len(research_data["research_phases"]),
        completed_steps=research_data["research_metadata"]["completed_steps"],
        structured_summaries=structured_summaries,
    )

    try:
        consolidation_result_iterator = research_consolidation_team.arun(
            consolidation_prompt, stream=True, stream_events=True
        )

        async for event in consolidation_result_iterator:
            yield event

        # Get the actual response after streaming
        consolidation_result = research_consolidation_team.get_last_run_output()
        consolidation_content = getattr(consolidation_result, "content", None)
        if consolidation_content is None:
            raise RuntimeError("Research consolidation returned no content.")

        # Store consolidated insights in session state
        consolidated_insight = {
            "consolidation_timestamp": datetime.now().isoformat(),
            "structured_data": consolidation_content,
            "research_phases_included": list(research_data["research_phases"].keys()),
            "total_findings_consolidated": len(all_findings),
        }

        session_state["customer_research"]["consolidated_insights"].append(
            consolidated_insight
        )

        # Return the structured Pydantic data directly
        yield StepOutput(content=consolidation_content, success=True)

    except Exception as e:
        yield StepOutput(
            content=f"Research consolidation failed: {str(e)}", success=False
        )
