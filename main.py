"""
Community Security Platform - Main Application
FastAPI backend with Google ADK agents
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Tuple
from datetime import datetime
import os
from dotenv import load_dotenv

from agents.security_agent import SecurityAgent, SecurityAlert
from agents.community_agent import CommunityAgent, CommunityEvent
from agents.election_agent import ElectionAgent, CandidateProfile
from agents.proximity_agent import ProximityAgent, ProximityRecommendation

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Community Security Platform",
    description="AI-powered community interaction and security platform",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "http://localhost:3000").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize agents
security_agent = SecurityAgent()
community_agent = CommunityAgent()
election_agent = ElectionAgent()
proximity_agent = ProximityAgent()


# --- Request/Response Models ---

class SecurityReportRequest(BaseModel):
    raw_report: str
    reporter_location: str
    community_context: Dict


class EventSuggestionRequest(BaseModel):
    community_profile: Dict
    season: str
    recent_events: List[str]


class NeighborIntroRequest(BaseModel):
    user1_profile: Dict
    user2_profile: Dict
    proximity_meters: float


class CandidateEvaluationRequest(BaseModel):
    candidate_statement: str
    community_values: List[str]


class ProximityRecommendationRequest(BaseModel):
    user_location: Tuple[float, float]
    user_interests: List[str]
    nearby_items: List[Dict]
    max_distance_km: Optional[float] = 5.0


# --- API Endpoints ---

@app.get("/")
async def root():
    return {
        "message": "Community Security Platform API",
        "version": "1.0.0",
        "agents": ["security", "community", "election", "proximity"]
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}


# --- Security Agent Endpoints ---

@app.post("/api/security/analyze-report", response_model=SecurityAlert)
async def analyze_security_report(request: SecurityReportRequest):
    """Analyze a raw security report and return structured alert"""
    try:
        alert = await security_agent.analyze_security_report(
            raw_report=request.raw_report,
            reporter_location=request.reporter_location,
            community_context=request.community_context
        )
        return alert
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/security/assess-threat")
async def assess_threat_level(
    alert: SecurityAlert,
    recent_alerts: List[SecurityAlert]
):
    """Assess threat patterns based on recent alerts"""
    try:
        assessment = await security_agent.assess_threat_level(alert, recent_alerts)
        return assessment
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/security/generate-briefing")
async def generate_briefing(
    alerts: List[SecurityAlert],
    time_period: str = "24 hours"
):
    """Generate community security briefing"""
    try:
        briefing = await security_agent.generate_community_briefing(alerts, time_period)
        return {"briefing": briefing}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# --- Community Agent Endpoints ---

@app.post("/api/community/suggest-events", response_model=List[CommunityEvent])
async def suggest_events(request: EventSuggestionRequest):
    """Get AI-generated event suggestions for the community"""
    try:
        events = await community_agent.suggest_community_events(
            community_profile=request.community_profile,
            season=request.season,
            recent_events=request.recent_events
        )
        return events
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/community/introduce-neighbors")
async def introduce_neighbors(request: NeighborIntroRequest):
    """Facilitate introduction between neighbors"""
    try:
        introduction = await community_agent.facilitate_neighbor_introduction(
            user1_profile=request.user1_profile,
            user2_profile=request.user2_profile,
            proximity_meters=request.proximity_meters
        )
        return introduction
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/community/analyze-sentiment")
async def analyze_sentiment(
    recent_posts: List[str],
    recent_alerts: List[str]
):
    """Analyze community sentiment"""
    try:
        sentiment = await community_agent.analyze_community_sentiment(
            recent_posts=recent_posts,
            recent_alerts=recent_alerts
        )
        return sentiment
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/community/generate-newsletter")
async def generate_newsletter(
    events: List[Dict],
    alerts: List[Dict],
    announcements: List[str],
    community_name: str
):
    """Generate community newsletter"""
    try:
        newsletter = await community_agent.generate_community_newsletter(
            events=events,
            alerts=alerts,
            announcements=announcements,
            community_name=community_name
        )
        return {"newsletter": newsletter}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/community/moderate-post")
async def moderate_post(
    post_content: str,
    community_guidelines: str
):
    """Moderate a community post"""
    try:
        moderation = await community_agent.moderate_community_post(
            post_content=post_content,
            community_guidelines=community_guidelines
        )
        return moderation
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# --- Election Agent Endpoints ---

@app.post("/api/election/evaluate-candidate")
async def evaluate_candidate(request: CandidateEvaluationRequest):
    """Evaluate a candidate's statement"""
    try:
        evaluation = await election_agent.evaluate_candidate_statement(
            candidate_statement=request.candidate_statement,
            community_values=request.community_values
        )
        return evaluation
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/election/compare-candidates")
async def compare_candidates(candidates: List[CandidateProfile]):
    """Generate candidate comparison guide"""
    try:
        comparison = await election_agent.generate_candidate_comparison(candidates)
        return {"comparison": comparison}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/election/detect-anomalies")
async def detect_anomalies(
    voting_patterns: List[Dict],
    community_size: int
):
    """Detect voting anomalies"""
    try:
        analysis = await election_agent.detect_voting_anomalies(
            voting_patterns=voting_patterns,
            community_size=community_size
        )
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/election/announce")
async def announce_election(
    election_type: str,
    positions: List[str],
    start_date: datetime,
    end_date: datetime,
    community_name: str
):
    """Generate election announcement"""
    try:
        announcement = await election_agent.generate_election_announcement(
            election_type=election_type,
            positions=positions,
            start_date=start_date,
            end_date=end_date,
            community_name=community_name
        )
        return {"announcement": announcement}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/election/results")
async def announce_results(
    results: Dict,
    total_voters: int,
    votes_cast: int
):
    """Generate election results report"""
    try:
        report = await election_agent.generate_election_results_report(
            results=results,
            total_voters=total_voters,
            votes_cast=votes_cast
        )
        return {"report": report}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# --- Proximity Agent Endpoints ---

@app.post("/api/proximity/recommendations", response_model=List[ProximityRecommendation])
async def get_proximity_recommendations(request: ProximityRecommendationRequest):
    """Get proximity-based recommendations"""
    try:
        recommendations = await proximity_agent.generate_proximity_recommendations(
            user_location=request.user_location,
            user_interests=request.user_interests,
            nearby_items=request.nearby_items,
            max_distance_km=request.max_distance_km
        )
        return recommendations
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/proximity/suggest-meetup")
async def suggest_meetup(
    participants_locations: List[Tuple[float, float]],
    preferences: Dict,
    available_venues: List[Dict]
):
    """Suggest optimal meetup location"""
    try:
        suggestion = await proximity_agent.suggest_meetup_location(
            participants_locations=participants_locations,
            preferences=preferences,
            available_venues=available_venues
        )
        return suggestion
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/proximity/analyze-hotspots")
async def analyze_hotspots(
    activity_data: List[Dict],
    time_period: str = "last 7 days"
):
    """Analyze community activity hotspots"""
    try:
        analysis = await proximity_agent.analyze_community_hotspots(
            activity_data=activity_data,
            time_period=time_period
        )
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/proximity/neighborhood-guide")
async def generate_guide(
    neighborhood_name: str,
    points_of_interest: List[Dict],
    safety_info: Dict,
    community_resources: List[Dict]
):
    """Generate neighborhood guide"""
    try:
        guide = await proximity_agent.generate_neighborhood_guide(
            neighborhood_name=neighborhood_name,
            points_of_interest=points_of_interest,
            safety_info=safety_info,
            community_resources=community_resources
        )
        return {"guide": guide}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
