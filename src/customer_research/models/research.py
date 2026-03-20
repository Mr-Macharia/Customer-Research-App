from typing import List
from pydantic import BaseModel, Field

# The structured output models for each research phase
class CustomerProfileResearch(BaseModel):
    """Structured customer profile research findings"""

    research_topic: str = Field(description="The customer research topic")
    target_demographics: List[str] = Field(description="Key demographic segments identified", min_length=2)
    customer_personas: List[str] = Field(description="Defined customer personas", min_length=2)
    pain_points: List[str] = Field(description="Major customer pain points discovered", min_length=3)
    motivations: List[str] = Field(description="Customer motivations and drivers", min_length=3)
    customer_journey: List[str] = Field(description="Key touchpoints in customer journey", min_length=3)
    behavioral_patterns: List[str] = Field(description="Customer behavioral insights", min_length=2)
    segmentation_insights: str = Field(description="Customer segmentation summary")
    confidence_score: float = Field(description="Confidence in findings (0.0 - 1.0)", ge=0.0, le=1.0)


class BusinessGoalsResearch(BaseModel):
    """Structured business goals research findings"""

    research_topic: str = Field(description="The business goals research topic")
    primary_objectives: List[str] = Field(description="Main business objectives identified", min_length=3)
    key_metrics: List[str] = Field(description="Important KPIs and success metrics", min_length=3)
    industry_trends: List[str] = Field(description="Relevant industry trends", min_length=3)
    competitive_landscape: List[str] = Field(description="Competitive analysis insights", min_length=2)
    growth_opportunities: List[str] = Field(description="Identified growth opportunities", min_length=2)
    strategic_challenges: List[str] = Field(description="Key challenges to address", min_length=2)
    market_positioning: str = Field(description="Market positioning analysis")
    success_factors: List[str] = Field(description="Critical success factors", min_length=2)
    confidence_score: float = Field(description="Confidence in findings (0.0 - 1.0)", ge=0.0, le=1.0)


class WebIntelligenceResearch(BaseModel):
    """Structured web intelligence research findings"""

    research_topic: str = Field(description="The web intelligence research topic")
    digital_presence: List[str] = Field(description="Digital presence insights", min_length=2)
    social_media_patterns: List[str] = Field(description="Social media engagement patterns", min_length=2)
    web_behavior: List[str] = Field(description="Web behavior analysis", min_length=2)
    digital_touchpoints: List[str] = Field(description="Key digital touchpoints", min_length=3)
    online_positioning: List[str] = Field(description="Online brand positioning insights", min_length=2)
    digital_marketing: List[str] = Field(description="Digital marketing strategies observed", min_length=2)
    engagement_metrics: str = Field(description="Engagement and interaction patterns summary")
    technology_stack: List[str] = Field(description="Technology platforms and tools identified", min_length=2)
    confidence_score: float = Field(description="Confidence in findings (0.0-1.0)", ge=0.0, le=1.0)
    

class ConsolidatedResearch(BaseModel):
    """Consolidated research findings from all phases"""

    research_query: str = Field(description="Original research query")
    key_insights: List[str] = Field(description="Top consolidated insights", min_length=5)
    customer_profile_summary: str = Field(description="Executive summary of customer profile")
    business_goals_summary: str = Field(description="Executive summary of business goals")
    web_intelligence_summary: str = Field(description="Executive summary of web intelligence")
    strategic_opportunities: List[str] = Field(description="Strategic opportunities identified", min_length=3)
    critical_findings: List[str] = Field(description="Most critical findings across all research", min_length=4)
    patterns_correlations: List[str] = Field(description="Patterns and correlations found", min_length=2)
    recommendations: List[str] = Field(description="High-level recommendations", min_length=3)
    research_confidence: float = Field(description="Overall research confidence (0.0-1.0)", ge=0.0, le=1.0)