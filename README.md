# cofeathers 🏘️
**Community Interaction Enhancement Platform**

## 📍 Problem

Modern communities grapple with multifaceted challenges, extending beyond traditional security concerns to include fostering robust engagement, streamlining information exchange, and facilitating active civic participation. Many existing solutions often fall short in providing a unified approach to these diverse needs, leading to fragmented efforts, information silos, and underutilized community potential. There's a critical need for an integrated platform that can intelligently address these varied community dynamics, empowering residents and enhancing overall community well-being.

## 💡 Solution

This project introduces **cofeathers**, a comprehensive AI-powered Community Interaction Platform, built with the **Google Agent Development Kit (ADK)**. It offers a multi-agent system designed to address the diverse challenges outlined, enhancing not only security but also fostering robust community engagement and streamlining civic participation. By leveraging advanced AI models like Gemini, the platform intelligently processes information, facilitates proactive communication, supports community-driven initiatives, and empowers democratic processes, creating a more connected, informed, and resilient community.

## 🏗️ Architecture

cofeathers is designed as a modular, multi-agent system built on the Google Agent Development Kit (ADK). Its architecture promotes scalability, flexibility, and intelligent automation across various community functions.

The core components include:

*   **Multi-Agent System:** A collection of specialized agents (e.g., Security Agent, Community Agent, Election Agent, Proximity Agent) that work collaboratively or sequentially to handle specific tasks.
*   **Custom Tools:** Python functions exposed to agents, allowing them to interact with external systems, perform data analysis, or execute specific actions (e.g., sending notifications, querying databases).
*   **Session Management & Memory:** Mechanisms to maintain context and history across interactions, enabling agents to provide more personalized and relevant responses over time.
*   **Gemini AI Integration:** Utilizes Google's Gemini models for natural language understanding, report summarization, content generation, and intelligent decision-making.
*   **FastAPI Backend:** Provides RESTful API endpoints for external applications and user interfaces to interact with the agent system.

```
CommunitySecurityApp/
├── agents/
│   ├── __init__.py                # Package initialization
│   ├── adk_security_agent.py      # Security alert processing (multi-agent orchestration)
│   ├── community_agent.py         # Community engagement and event suggestions
│   ├── election_agent.py          # Tools for democratic processes and candidate evaluation
│   └── proximity_agent.py         # Location-based features and recommendations
├── main.py                        # FastAPI application server with API endpoints
├── demo.py                        # Interactive demonstration script for agents
├── requirements.txt               # Project dependencies
├── .env.example                   # Template for environment variables (e.g., API keys)
└── README.md                      # Project documentation
```

## 🖼️ Diagrams and Images

### System Architecture

```mermaid
graph TB
    subgraph "User Layer"
        UI[Web/Mobile UI]
        API_Client[API Clients]
    end
    
    subgraph "API Layer"
        FastAPI[FastAPI Server<br/>main.py]
    end
    
    subgraph "Agent Layer"
        SA[Security Agent<br/>Alert Processing]
        CA[Community Agent<br/>Engagement & Events]
        EA[Election Agent<br/>Democratic Processes]
        PA[Proximity Agent<br/>Location Features]
    end
    
    subgraph "ADK Components"
        LLM[LlmAgent<br/>Google ADK]
        Runner[InMemoryRunner<br/>Execution]
        Tools[Custom Tools<br/>Python Functions]
    end
    
    subgraph "AI Layer"
        Gemini[Google Gemini<br/>gemini-2.0-flash-exp]
    end
    
    subgraph "Data Layer"
        DB[(Database<br/>PostgreSQL)]
        Cache[(Redis Cache)]
    end
    
    UI --> FastAPI
    API_Client --> FastAPI
    
    FastAPI --> SA
    FastAPI --> CA
    FastAPI --> EA
    FastAPI --> PA
    
    SA --> LLM
    CA --> LLM
    EA --> LLM
    PA --> LLM
    
    LLM --> Runner
    Runner --> Tools
    LLM --> Gemini
    
    Tools --> DB
    Tools --> Cache
    
    style Gemini fill:#4285f4,color:#fff
    style FastAPI fill:#009688,color:#fff
    style LLM fill:#34a853,color:#fff
```

### Multi-Agent Security Processing Flow

```mermaid
sequenceDiagram
    participant User
    participant API as FastAPI
    participant System as SecurityAgentSystem
    participant Analyzer as Analyzer Agent
    participant Coordinator as Coordinator Agent
    participant Notifier as Notification Agent
    participant Gemini as Gemini AI
    participant DB as Database
    
    User->>API: POST /api/security/analyze-report
    API->>System: process_security_report()
    
    rect rgb(200, 220, 240)
        Note over System,Gemini: Step 1: Analysis Phase
        System->>Analyzer: Analyze raw report
        Analyzer->>Gemini: Extract structured data
        Gemini-->>Analyzer: Alert details (type, severity, location)
        Analyzer-->>System: SecurityAlert object
    end
    
    rect rgb(220, 240, 200)
        Note over System,DB: Step 2: Coordination Phase
        System->>Coordinator: Review alert & check patterns
        Coordinator->>DB: Query recent alerts
        DB-->>Coordinator: Recent incidents
        Coordinator->>Gemini: Assess threat patterns
        Gemini-->>Coordinator: Pattern analysis
        Coordinator-->>System: Coordination result
    end
    
    rect rgb(240, 220, 200)
        Note over System,User: Step 3: Notification Phase
        System->>Notifier: Broadcast alert
        Notifier->>Gemini: Generate safety tips
        Gemini-->>Notifier: Contextual advice
        Notifier->>DB: Log notification
        Notifier-->>System: Broadcast status
    end
    
    System-->>API: Complete alert with actions
    API-->>User: JSON response with alert details
```

### Community Engagement Workflow

```mermaid
graph LR
    subgraph "Input"
        Profile[Community Profile]
        Context[Season & History]
    end
    
    subgraph "Community Agent"
        EventPlanner[Event Planner<br/>Agent]
        Connector[Neighbor<br/>Connector]
        Sentiment[Sentiment<br/>Analyzer]
        Newsletter[Newsletter<br/>Writer]
        Moderator[Content<br/>Moderator]
    end
    
    subgraph "AI Processing"
        Gemini[Gemini AI]
    end
    
    subgraph "Output"
        Events[Event Suggestions]
        Intros[Neighbor Introductions]
        Analysis[Community Insights]
        Content[Newsletter Content]
        Moderation[Content Approval]
    end
    
    Profile --> EventPlanner
    Context --> EventPlanner
    EventPlanner --> Gemini
    Gemini --> Events
    
    Profile --> Connector
    Connector --> Gemini
    Gemini --> Intros
    
    Profile --> Sentiment
    Sentiment --> Gemini
    Gemini --> Analysis
    
    Events --> Newsletter
    Analysis --> Newsletter
    Newsletter --> Gemini
    Gemini --> Content
    
    Content --> Moderator
    Moderator --> Gemini
    Gemini --> Moderation
    
    style Gemini fill:#4285f4,color:#fff
    style EventPlanner fill:#34a853,color:#fff
    style Connector fill:#34a853,color:#fff
    style Sentiment fill:#34a853,color:#fff
    style Newsletter fill:#34a853,color:#fff
    style Moderator fill:#34a853,color:#fff
```

### Election Integrity Process

```mermaid
stateDiagram-v2
    [*] --> Announcement: Election Called
    
    Announcement --> CandidateRegistration: Announce Election
    
    CandidateRegistration --> Evaluation: Candidates Submit Statements
    
    Evaluation --> VoterGuide: Evaluate Statements
    note right of Evaluation
        - Clarity assessment
        - Values alignment
        - Feasibility check
        - Leadership qualities
    end note
    
    VoterGuide --> VotingPeriod: Publish Comparison
    
    VotingPeriod --> AnomalyDetection: Votes Cast
    note right of AnomalyDetection
        - Pattern analysis
        - Duplicate detection
        - Turnout monitoring
        - Integrity scoring
    end note
    
    AnomalyDetection --> ResultsReport: Voting Closes
    
    ResultsReport --> [*]: Announce Winners
    note right of ResultsReport
        - Transparent results
        - Vote counts
        - Thank candidates
        - Next steps
    end note
```

### Proximity-Based Features

```mermaid
graph TD
    subgraph "User Context"
        Location[User Location<br/>GPS Coordinates]
        Interests[User Interests<br/>Preferences]
    end
    
    subgraph "Data Sources"
        Events[Nearby Events]
        Alerts[Security Alerts]
        Neighbors[Neighbor Profiles]
        Venues[Community Venues]
    end
    
    subgraph "Proximity Agent"
        Distance[Distance<br/>Calculator]
        Recommender[Recommendation<br/>Engine]
        Optimizer[Meetup<br/>Optimizer]
        Hotspot[Hotspot<br/>Analyzer]
    end
    
    subgraph "AI Analysis"
        Gemini[Gemini AI<br/>Relevance Scoring]
    end
    
    subgraph "Output"
        Recommendations[Personalized<br/>Recommendations]
        MeetupSpot[Optimal<br/>Meeting Location]
        Insights[Community<br/>Activity Insights]
    end
    
    Location --> Distance
    Events --> Distance
    Alerts --> Distance
    Neighbors --> Distance
    Venues --> Distance
    
    Distance --> Recommender
    Interests --> Recommender
    Recommender --> Gemini
    Gemini --> Recommendations
    
    Location --> Optimizer
    Venues --> Optimizer
    Optimizer --> Gemini
    Gemini --> MeetupSpot
    
    Events --> Hotspot
    Alerts --> Hotspot
    Hotspot --> Gemini
    Gemini --> Insights
    
    style Gemini fill:#4285f4,color:#fff
    style Distance fill:#fbbc04,color:#000
    style Recommender fill:#34a853,color:#fff
    style Optimizer fill:#34a853,color:#fff
    style Hotspot fill:#34a853,color:#fff
```

### Data Flow Architecture

```mermaid
flowchart TB
    subgraph "External Input"
        UserReport[User Security Report]
        EventRequest[Event Suggestion Request]
        CandidateData[Candidate Information]
        LocationData[Location Data]
    end
    
    subgraph "Processing Pipeline"
        Validation[Input Validation<br/>& Sanitization]
        AgentRouter[Agent Router<br/>Route to Appropriate Agent]
        
        subgraph "Agent Processing"
            AgentExec[Agent Execution<br/>LlmAgent + Runner]
            ToolExec[Tool Execution<br/>Custom Functions]
            AICall[Gemini API Call<br/>NLP & Analysis]
        end
        
        Memory[Session Memory<br/>Context Retention]
    end
    
    subgraph "Data Storage"
        Alerts[(Security Alerts)]
        Events[(Community Events)]
        Elections[(Election Data)]
        Analytics[(Analytics & Logs)]
    end
    
    subgraph "Output"
        APIResponse[JSON API Response]
        Notifications[Push Notifications]
        Reports[Generated Reports]
    end
    
    UserReport --> Validation
    EventRequest --> Validation
    CandidateData --> Validation
    LocationData --> Validation
    
    Validation --> AgentRouter
    
    AgentRouter --> AgentExec
    AgentExec --> ToolExec
    AgentExec --> AICall
    AICall --> Memory
    
    ToolExec --> Alerts
    ToolExec --> Events
    ToolExec --> Elections
    ToolExec --> Analytics
    
    Memory --> APIResponse
    Alerts --> APIResponse
    Events --> APIResponse
    Elections --> APIResponse
    
    APIResponse --> Notifications
    APIResponse --> Reports
    
    style AICall fill:#4285f4,color:#fff
    style AgentExec fill:#34a853,color:#fff
    style Memory fill:#fbbc04,color:#000
```

## 🌟 Overview

This platform showcases advanced ADK features through a real-world application for comprehensive community management and interaction. It demonstrates multi-agent collaboration, custom tool creation, session management, and more, applied to various aspects of community life.

### ✨ Features

*   **Multi-Agent System:** Sequential agent execution for security analysis, coordination, and notification.
*   **Custom Tools:** Python functions used as tools for agents to perform specific actions.
*   **Sessions & Memory:** Session management to maintain context across interactions.
*   **Intelligent Alert Processing**: Converts unstructured security reports into structured, actionable alerts using Gemini AI.
*   **Community Engagement Tools**: AI-powered suggestions for events, neighbor introductions, and content moderation.
*   **Election Integrity**: Tools for candidate evaluation, voter guides, and election announcements.
*   **Proximity-Based Features**: Location-aware recommendations and insights.

## 🚀 Setup Instructions

Please follow the "Quick Start" section below for detailed instructions on how to set up the environment, install dependencies, configure API keys, and run the demo.

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- A Google API Key with the Gemini API enabled. You can get one from [Google AI Studio](https://makersuite.google.com/app/apikey).

### Installation & Running the Demo

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd CommunitySecurityApp
    ```

2.  **Set up the environment:**
    It is recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure your API Key:**
    Copy the example environment file and add your key.
    ```bash
    cp .env.example .env
    ```
    Now, edit the `.env` file and paste your `GOOGLE_API_KEY`.

5.  **Run the demo:**
    ```bash
    python demo.py
    ```
    This will run a series of demonstrations for all the agents in the platform.

## 📖 Usage Examples

The `demo.py` file provides a comprehensive demonstration of how to use the agents. Below are some illustrative examples.

### Multi-Agent Security Processing

```python
from agents.adk_security_agent import SecurityAgentSystem
import asyncio

async def process_report():
    # Initialize multi-agent system
    system = SecurityAgentSystem()
    
    # Process through agent pipeline
    summary = await system.process_security_report(
        raw_report="I saw someone breaking into a car on Main Street",
        reporter_location="Main Street Park",
        community_context={"name": "Main Street", "size": 150}
    )
    
    print(summary)

asyncio.run(process_report())
```

### Community Event Suggestions

```python
from agents import CommunityAgent
import asyncio

async def suggest_events():
    agent = CommunityAgent()
    
    events = await agent.suggest_community_events(
        community_profile={
            "size": 200,
            "demographics": "Mixed families",
            "interests": ["outdoor activities", "safety"]
        },
        season="Summer",
        recent_events=["Block Party"]
    )
    
    for event in events:
        print(f"{event.title}: {event.description}")

asyncio.run(suggest_events())
```

### Proximity-Based Recommendations

```python
from agents import ProximityAgent
import asyncio

async def get_recommendations():
    agent = ProximityAgent()
    
    recommendations = await agent.generate_proximity_recommendations(
        user_location=(40.7128, -74.0060),
        user_interests=["community events", "safety"],
        nearby_items=[{"type": "event", "title": "...", "latitude": 40.7138, "longitude": -74.0070}],
        max_distance_km=2.0
    )
    
    for rec in recommendations:
        print(f"{rec.title} - {rec.distance_meters:.0f}m away")

asyncio.run(get_recommendations())
```

## 🔌 API Endpoints

This project also includes a FastAPI server (`main.py`) to expose the agents' capabilities as a REST API.

To run the server:
```bash
python main.py
```
Or for development with auto-reload:
```bash
uvicorn main:app --reload
```
API documentation will be available at `http://localhost:8000/docs`.

### API Endpoints Reference

#### General Endpoints
- `GET /` - API information and available agents
- `GET /health` - Health check endpoint

#### Security Agent Endpoints

**Analyze Security Report**
```http
POST /api/security/analyze-report
Content-Type: application/json

{
  "raw_report": "I saw someone breaking into a car on Main Street",
  "reporter_location": "Main Street Park",
  "community_context": {
    "name": "Main Street Community",
    "size": 150
  }
}
```
Returns: `SecurityAlert` object with structured alert data

**Assess Threat Level**
```http
POST /api/security/assess-threat
Content-Type: application/json

{
  "alert": { /* SecurityAlert object */ },
  "recent_alerts": [ /* Array of SecurityAlert objects */ ]
}
```
Returns: Threat assessment with pattern detection

**Generate Security Briefing**
```http
POST /api/security/generate-briefing
Content-Type: application/json

{
  "alerts": [ /* Array of SecurityAlert objects */ ],
  "time_period": "24 hours"
}
```
Returns: Professional security briefing for community leaders

#### Community Agent Endpoints

**Suggest Community Events**
```http
POST /api/community/suggest-events
Content-Type: application/json

{
  "community_profile": {
    "size": 200,
    "demographics": "Mixed families",
    "interests": ["outdoor activities", "safety"]
  },
  "season": "Summer",
  "recent_events": ["Block Party", "Safety Workshop"]
}
```
Returns: Array of `CommunityEvent` suggestions

**Introduce Neighbors**
```http
POST /api/community/introduce-neighbors
Content-Type: application/json

{
  "user1_profile": {
    "interests": ["gardening", "community safety"],
    "skills": ["first aid"],
    "looking_for": "community connections"
  },
  "user2_profile": {
    "interests": ["gardening", "cooking"],
    "skills": ["carpentry"],
    "looking_for": "hobby partners"
  },
  "proximity_meters": 150.0
}
```
Returns: Personalized introduction message and conversation starters

**Analyze Community Sentiment**
```http
POST /api/community/analyze-sentiment
Content-Type: application/json

{
  "recent_posts": ["Great block party!", "Concerned about parking"],
  "recent_alerts": ["Noise complaint on Oak St"]
}
```
Returns: Sentiment analysis with recommendations

**Generate Newsletter**
```http
POST /api/community/generate-newsletter
Content-Type: application/json

{
  "events": [{"title": "Summer BBQ", "description": "..."}],
  "alerts": [{"type": "Safety", "description": "..."}],
  "announcements": ["New playground opening"],
  "community_name": "Oakwood Community"
}
```
Returns: Formatted newsletter content

**Moderate Post**
```http
POST /api/community/moderate-post
Content-Type: application/json

{
  "post_content": "Check out this community event!",
  "community_guidelines": "Be respectful, no spam, family-friendly"
}
```
Returns: Moderation decision with concerns and recommendations

#### Election Agent Endpoints

**Evaluate Candidate**
```http
POST /api/election/evaluate-candidate
Content-Type: application/json

{
  "candidate_statement": "I will improve community safety and engagement...",
  "community_values": ["safety", "transparency", "inclusivity"]
}
```
Returns: Evaluation scores and analysis

**Compare Candidates**
```http
POST /api/election/compare-candidates
Content-Type: application/json

{
  "candidates": [
    {
      "user_id": "user123",
      "statement": "...",
      "qualifications": ["Community organizer"],
      "community_involvement": "5 years",
      "vision": "..."
    }
  ]
}
```
Returns: Unbiased candidate comparison guide

**Detect Voting Anomalies**
```http
POST /api/election/detect-anomalies
Content-Type: application/json

{
  "voting_patterns": [
    {"timestamp": "2024-01-15T10:00:00", "voter_id": "...", "candidate_id": "..."}
  ],
  "community_size": 500
}
```
Returns: Anomaly detection report with integrity score

**Announce Election**
```http
POST /api/election/announce
Content-Type: application/json

{
  "election_type": "Community Board",
  "positions": ["President", "Secretary"],
  "start_date": "2024-02-01T00:00:00",
  "end_date": "2024-02-15T23:59:59",
  "community_name": "Oakwood Community"
}
```
Returns: Engaging election announcement

**Announce Results**
```http
POST /api/election/results
Content-Type: application/json

{
  "results": {
    "President": {"John Doe": 150, "Jane Smith": 120}
  },
  "total_voters": 500,
  "votes_cast": 270
}
```
Returns: Transparent election results report

#### Proximity Agent Endpoints

**Get Proximity Recommendations**
```http
POST /api/proximity/recommendations
Content-Type: application/json

{
  "user_location": [40.7128, -74.0060],
  "user_interests": ["community events", "safety"],
  "nearby_items": [
    {
      "type": "event",
      "title": "Block Party",
      "latitude": 40.7138,
      "longitude": -74.0070,
      "description": "Annual summer celebration"
    }
  ],
  "max_distance_km": 2.0
}
```
Returns: Array of `ProximityRecommendation` objects

**Suggest Meetup Location**
```http
POST /api/proximity/suggest-meetup
Content-Type: application/json

{
  "participants_locations": [
    [40.7128, -74.0060],
    [40.7138, -74.0070]
  ],
  "preferences": {"type": "cafe", "accessibility": true},
  "available_venues": [
    {
      "name": "Community Center",
      "type": "public",
      "latitude": 40.7133,
      "longitude": -74.0065
    }
  ]
}
```
Returns: Optimal meetup location with reasoning

**Analyze Activity Hotspots**
```http
POST /api/proximity/analyze-hotspots
Content-Type: application/json

{
  "activity_data": [
    {
      "type": "event",
      "latitude": 40.7128,
      "longitude": -74.0060,
      "description": "Community gathering"
    }
  ],
  "time_period": "last 7 days"
}
```
Returns: Hotspot analysis with recommendations

**Generate Neighborhood Guide**
```http
POST /api/proximity/neighborhood-guide
Content-Type: application/json

{
  "neighborhood_name": "Oakwood District",
  "points_of_interest": [
    {"name": "Central Park", "type": "park", "description": "..."}
  ],
  "safety_info": {
    "crime_rate": "Low",
    "watch_programs": "Yes",
    "response_time": "Fast"
  },
  "community_resources": [
    {"name": "Community Center", "description": "..."}
  ]
}
```
Returns: Comprehensive neighborhood guide

For interactive API documentation with request/response schemas and testing capabilities, visit `http://localhost:8000/docs` when the server is running.

## 🚨 Troubleshooting

### "Module not found"
Ensure you have installed the dependencies in your activated virtual environment:
```bash
pip install -r requirements.txt
```

### "GOOGLE_API_KEY not found"
Make sure you have created a `.env` file and added your API key to it.

---

**Built with ❤️ for safer, more connected communities**
