from agno.workflow import Workflow, Step, Parallel
from customer_research.config.settings import workflow_db

from customer_research.steps.session_state import set_session_state_step
from customer_research.steps.customer_profile import customer_profile_research_step
from customer_research.steps.business_goals import customer_biz_goals_research_step
from customer_research.steps.web_intelligence import web_intelligence_research_step
from customer_research.steps.research_consolidation import (
    customer_report_consolidation_step,
)
from customer_research.steps.task_recommender import task_recommender_step


# Define workflow steps
set_session_state_step_obj = Step(
    name="Set Session State",
    executor=set_session_state_step,
)

customer_profile_research_step_obj = Step(
    name="Customer Profile Research",
    executor=customer_profile_research_step,
)

customer_biz_goals_research_step_obj = Step(
    name="Customer Business Goals Research",
    executor=customer_biz_goals_research_step,
)

web_intelligence_research_step_obj = Step(
    name="Web Intelligence Research",
    executor=web_intelligence_research_step,
)

customer_report_consolidation_step_obj = Step(
    name="Customer Report Consolidation",
    executor=customer_report_consolidation_step,
)

task_recommender_step_obj = Step(
    name="Task Recommender",
    executor=task_recommender_step,
)

customer_research_workflow = Workflow(
    name="Customer Research Pipeline",
    description="Comprehensive customer research with parallel execution and session state management",
    db=workflow_db,
    steps=[
        set_session_state_step_obj,
        Parallel(
            customer_profile_research_step_obj,
            customer_biz_goals_research_step_obj,
            web_intelligence_research_step_obj,
            name="Parallel Research Phase",
        ),
        customer_report_consolidation_step_obj,
        task_recommender_step_obj,
    ],
)
