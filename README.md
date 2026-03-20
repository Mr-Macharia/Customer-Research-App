# Customer Research Workflow

An AI-powered customer research application built with the Agno framework. This workflow performs in-depth customer analysis by conducting parallel research across domains including customer profiles, business goals, and web intelligence, then consolidates findings into actionable insights and task recommendations.

<img width="1453" height="796" alt="image" src="https://github.com/user-attachments/assets/187e1608-1042-4c82-965b-cdedd9d30274" />
<img width="1453" height="796" alt="image" src="https://github.com/user-attachments/assets/4c484a61-381b-4c99-b5ac-ed84889c4456" />


## What This Code Does

The Customer Research Workflow is designed to provide businesses with deep, actionable insights about their customers. It leverages multiple AI agents working in parallel to research:

- **Customer Profile Research**: Analyzes target demographics, customer personas, pain points, motivations, and customer journey touchpoints
- **Business Goals Research**: Examines primary objectives, key metrics, industry trends, competitive landscape, and strategic challenges
- **Web Intelligence Research**: Investigates digital presence, social media patterns, web behavior, and technology stacks

The workflow then consolidates all research findings into a comprehensive report with strategic opportunities, critical findings, and actionable task recommendations.

## How It Works

The application uses Agno's workflow system to orchestrate a multi-step research pipeline:

1. **Session State Setup**: Initializes the research session with workflow configuration and preferences
2. **Parallel Research Phase**: Executes three specialized AI agents simultaneously:
   - Customer Profile Agent (with web search capabilities)
   - Business Goals Agent (with web search capabilities)
   - Web Intelligence Agent (with web search capabilities)
3. **Research Consolidation**: Combines all findings into structured insights with confidence scoring
4. **Task Recommendation**: Generates actionable recommendations based on consolidated research

Each research phase produces structured outputs with confidence scores, ensuring reliable and quantifiable insights. The workflow uses Azure OpenAI GPT-4o as the language model and includes web search tools for real-time data gathering.

## Framework: Agno

This application is built using the [Agno framework](https://docs.agno.com/), a powerful toolkit for creating AI agents and workflows. Agno provides:

- Agent orchestration and management
- Workflow execution with parallel processing
- Built-in tools integration (web search, etc.)
- Structured output handling
- Session state management
- FastAPI integration via AgentOS

## Prerequisites

- Python 3.10 or higher
- Azure OpenAI API access (for GPT-4o model)
- Required Python packages (installed via pip)

## Installation

1. Clone or download this repository
2. Navigate to the project root directory
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   Or install in development mode:
   ```bash
   pip install -e .
   ```

## Configuration

Create a `.env` file in the project root with your Azure OpenAI credentials(reffer to .env.example):

```env
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_ENDPOINT=your_endpoint_here
```

## Running the Application

1. Navigate to the source directory:
   ```bash
   cd src/customer_research
   ```

2. Start the FastAPI development server:
   ```bash
   fastapi dev app.py --port 8000
   ```

   The application will start on port 8000 by default. You can specify a different port using the `--port` parameter e.g `fastapi dev app.py --port 8001`.

## Using the Application

Once the server is running, access the application through the [Agent OS website](https://os.agno.com/). Agent OS provides a user-friendly interface for interacting with AI workflows and agents.

From Agent OS, you can:
- Start new customer research workflows
- Monitor workflow execution in real-time
- View research findings and recommendations
- Manage multiple research sessions

## Project Structure

```
src/customer_research/
├── app.py                 # Main FastAPI application entry point
├── main.py                # Alternative entry point (currently empty)
├── workflows/
│   └── customer_research.py  # Main workflow definition
├── agents/                # Specialized AI agents
│   ├── customer_profile.py
│   ├── business_goals.py
│   ├── web_intelligence.py
│   └── task_recommender.py
├── steps/                 # Workflow step implementations
├── models/                # Pydantic data models
├── config/                # Configuration and settings
├── services/              # Supporting services
├── utils/                 # Utility functions and prompts
└── teams/                 # Team of Agents
```

## Key Features

- **Parallel Processing**: Multiple research agents work simultaneously for faster insights
- **Structured Outputs**: All research findings follow consistent, parseable schemas
- **Confidence Scoring**: Each research phase includes confidence metrics
- **Web Integration**: Real-time web search capabilities for current data
- **Session Management**: Persistent workflow state across executions
- **FastAPI Integration**: RESTful API endpoints for programmatic access
- **Agent OS Compatible**: User-friendly web interface through Agent OS

## Development

The application uses modern Python practices with:
- Type hints throughout the codebase
- Pydantic models for data validation
- Modular architecture for easy extension
- SQLite database for workflow persistence
