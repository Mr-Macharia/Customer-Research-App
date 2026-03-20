from agno.workflow.types import StepInput


def get_session_state(step_input: StepInput) -> dict:
    """Return mutable workflow session state for step executors."""
    if step_input.workflow_session is None:
        raise RuntimeError("Workflow session is not available in StepInput.")

    if step_input.workflow_session.session_data is None:
        step_input.workflow_session.session_data = {}

    return step_input.workflow_session.session_data
