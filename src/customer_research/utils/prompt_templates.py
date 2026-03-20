import json
from typing import Any


def build_customer_profile_prompt(
    customer_query: str,
    workflow_id: str,
    previous_content: str | None,
) -> str:
    previous_context = (
        previous_content[:300] if previous_content else "Initial research"
    )

    return f"""
    CUSTOMER PROFILE RESEARCH REQUEST:

    Research Query: {customer_query}
    Session Context: {workflow_id}
    Previous Context: {previous_context}

    RESEARCH OBJECTIVES:
    1. Identify target customer demographics and psychographics
    2. Understand customer personas and segmentation
    3. Analyze customer pain points and motivations
    4. Research customer journey and touchpoints
    5. Identify customer preferences and behaviors

    Provide comprehensive customer profile insights with specific data points and actionable findings.
    """


def build_business_goals_prompt(
    customer_query: str,
    workflow_id: str,
    research_depth: str,
) -> str:
    return f"""
    CUSTOMER BUSINESS GOALS RESEARCH REQUEST:

    Research Query: {customer_query}
    Session Context: {workflow_id}
    Research Depth: {research_depth}

    RESEARCH OBJECTIVES:
    1. Identify customer's primary business objectives and KPIs
    2. Understand success metrics and performance indicators
    3. Analyze industry trends affecting customer goals
    4. Research competitive landscape and market positioning
    5. Identify growth opportunities and challenges

    Provide detailed business goals analysis with strategic insights and market context.
    """


def build_web_intelligence_prompt(
    customer_query: str,
    workflow_id: str,
    analysis_style: str,
) -> str:
    return f"""
    WEB INTELLIGENCE RESEARCH REQUEST:

    Research Query: {customer_query}
    Session Context: {workflow_id}
    Analysis Style: {analysis_style}

    RESEARCH OBJECTIVES:
    1. Analyze customer's digital presence and online footprint
    2. Research social media activity and engagement patterns
    3. Understand web behavior and digital touchpoints
    4. Identify online brand positioning and messaging
    5. Analyze digital marketing strategies and channels

    Provide comprehensive web intelligence with digital insights and online behavior analysis.
    """


def build_research_consolidation_prompt(
    customer_query: str,
    workflow_id: str,
    total_research_phases: int,
    completed_steps: int,
    structured_summaries: dict[str, Any],
) -> str:
    profile_summary = (
        json.dumps(structured_summaries.get("profile", {}), indent=2)
        if "profile" in structured_summaries
        else "No structured data available"
    )
    business_goals_summary = (
        json.dumps(structured_summaries.get("business_goals", {}), indent=2)
        if "business_goals" in structured_summaries
        else "No structured data available"
    )
    web_intelligence_summary = (
        json.dumps(structured_summaries.get("web_intelligence", {}), indent=2)
        if "web_intelligence" in structured_summaries
        else "No structured data available"
    )

    return f"""
    COMPREHENSIVE CUSTOMER RESEARCH CONSOLIDATION (STRUCTURED DATA):

    Original Query: {customer_query}
    Session ID: {workflow_id}
    Total Research Phases: {total_research_phases}
    Completed Steps: {completed_steps}

    STRUCTURED RESEARCH FINDINGS TO CONSOLIDATE:

    Customer Profile Research:
    {profile_summary}

    Business Goals Research:
    {business_goals_summary}

    Web Intelligence Research:
    {web_intelligence_summary}

    CONSOLIDATION OBJECTIVES:
    1. Synthesize all structured research findings into cohesive customer insights
    2. Identify patterns, correlations, and key themes across customer profile, business goals, and web intelligence
    3. Create comprehensive consolidated view with strategic opportunities
    4. Highlight critical findings and cross-research correlations
    5. Provide executive summaries and high-level recommendations
    6. Structure response according to ConsolidatedResearch model

    Create a detailed, consolidated customer research report that integrates all structured findings.
    """


def build_task_recommendation_prompt(
    customer_query: str,
    workflow_id: str,
    consolidated_structured_data: dict[str, Any],
    workflow_config: dict[str, Any],
    research_prefs: dict[str, Any],
    total_research_phases: int,
    completed_steps: int,
) -> str:
    structured_insights = (
        json.dumps(consolidated_structured_data, indent=2)
        if consolidated_structured_data
        else "No structured consolidated research available"
    )

    return f"""
    STRATEGIC TASK RECOMMENDATIONS REQUEST (BASED ON STRUCTURED DATA):

    Research Query: {customer_query}
    Session Context: {workflow_id}

    CONSOLIDATED RESEARCH INSIGHTS (STRUCTURED):
    {structured_insights}

    WORKFLOW CONFIGURATION:
    - Research Depth: {workflow_config["research_depth"]}
    - Focus Areas: {", ".join(workflow_config["focus_areas"])}
    - Recommendation Type: {research_prefs["recommendation_type"]}
    - Reporting Level: {research_prefs["reporting_level"]}

    SESSION RESEARCH SUMMARY:
    - Total Research Phases: {total_research_phases}
    - Completed Analysis Steps: {completed_steps}
    - Research Duration: Session-based analysis

    RECOMMENDATION OBJECTIVES:
    1. Generate specific, actionable tasks based on research findings
    2. Prioritize recommendations by impact, urgency, and feasibility
    3. Create detailed action plans with timelines and success metrics
    4. Align recommendations with identified customer goals and pain points
    5. Provide implementation guidance and resource requirements

    Create comprehensive task recommendations with clear action items and strategic priorities.
    """
