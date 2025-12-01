"""
Community Interaction Agent using Google ADK
Facilitates community engagement, event planning, and neighbor connections
"""

from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini

import os
from typing import Dict, List, Optional
from pydantic import BaseModel
from datetime import datetime
import json

class CommunityEvent(BaseModel):
    """Community event model"""
    title: str
    description: str
    event_type: str  # social, safety, educational, entertainment
    suggested_date: str
    suggested_location: str
    target_audience: str
    estimated_attendees: int
    required_resources: List[str]

def suggest_community_events_func(
    community_profile: Dict,
    season: str,
    recent_events: List[str]
) -> List[CommunityEvent]:
    """
    Generate personalized community event suggestions based on community profile.
    
    Args:
        community_profile: A dictionary with 'size', 'demographics', and 'interests'.
        season: The current season (e.g., "Summer").
        recent_events: A list of recent event names.
    
    Returns:
        A list of suggested community events.
    """
    # In a real application, this tool could use a model to generate creative event ideas.
    # For this refactoring, we'll keep the logic simple.
    suggestions = []
    if "families" in community_profile.get("demographics", ""):
        suggestions.append(CommunityEvent(
            title="Family Fun Day",
            description="A day of games, food, and activities for all ages.",
            event_type="social",
            suggested_date=f"A sunny weekend in {season}",
            suggested_location="Community Park",
            target_audience="All families",
            estimated_attendees=100,
            required_resources=["Tents", "BBQ Grills", "Games"]
        ))
    if "sports" in community_profile.get("interests", []):
        suggestions.append(CommunityEvent(
            title="Neighborhood Sports Tournament",
            description="Friendly competition in basketball and soccer.",
            event_type="entertainment",
            suggested_date="Third Saturday of the month",
            suggested_location="Local Sports Complex",
            target_audience="Teenagers and adults",
            estimated_attendees=50,
            required_resources=["Sports equipment", "Referees", "First aid"]
        ))
    return suggestions

def facilitate_neighbor_introduction_func(
    user1_profile: Dict,
    user2_profile: Dict,
    proximity_meters: float
) -> Dict:
    """
    Generate a personalized introduction message between neighbors.
    
    Args:
        user1_profile: Profile of the first user.
        user2_profile: Profile of the second user.
        proximity_meters: Distance between the users.
    
    Returns:
        A dictionary with an introduction message and conversation starters.
    """
    common_interests = list(set(user1_profile.get("interests", [])) & set(user2_profile.get("interests", [])))
    
    message = f"Hello! You and your neighbor, who lives just {proximity_meters:.0f} meters away, seem to have some things in common."
    if common_interests:
        message += f" You both share an interest in {', '.join(common_interests)}."

    collaboration_ideas = []
    if "gardening" in common_interests:
        collaboration_ideas.append("Start a community garden together!")

    return {
        "introduction_message": message,
        "common_interests": common_interests,
        "conversation_starters": ["Ask about their favorite local spot.", "Share what you love about the neighborhood."],
        "collaboration_ideas": collaboration_ideas,
    }

def analyze_community_sentiment_func(
    recent_posts: List[str],
    recent_alerts: List[str]
) -> Dict:
    """
    Analyze overall community sentiment and provide insights.
    
    Args:
        recent_posts: A list of recent community posts.
        recent_alerts: A list of recent security alerts.
        
    Returns:
        A dictionary with sentiment analysis.
    """
    # This is a simplified version. A real implementation would use a model for sentiment analysis.
    sentiment = "positive"
    concerns = []
    if len(recent_alerts) > 5:
        sentiment = "concerned"
        concerns.append("High number of recent security alerts.")
    
    return {
        "overall_sentiment": sentiment,
        "sentiment_score": 0.85 if sentiment == "positive" else 0.45,
        "main_topics": ["Community events", "Local news"],
        "concerns": concerns,
    }

def generate_community_newsletter_func(
    events: List[Dict],
    alerts: List[Dict],
    announcements: List[str],
    community_name: str
) -> str:
    """
    Generate an engaging community newsletter.
    
    Args:
        events: A list of upcoming events.
        alerts: A list of recent safety alerts.
        announcements: General announcements.
        community_name: The name of the community.
        
    Returns:
        A markdown-formatted newsletter.
    """
    
    events_text = "\n".join([f"- {e.get('title', 'Event')}" for e in events])
    alerts_text = "\n".join([f"- {a.get('description', 'Alert')}" for a in alerts])
    announcements_text = "\n".join([f"- {a}" for a in announcements])

    return f"""
# {community_name} Weekly Newsletter

Hello everyone! Here's what's happening in our community.

## Upcoming Events
{events_text}

## Safety Updates
{alerts_text}

## Announcements
{announcements_text}

Let's continue to make our community a great place to live!
    """

def moderate_community_post_func(
    post_content: str,
    community_guidelines: str
) -> Dict:
    """
    Moderate community posts for appropriateness.
    
    Args:
        post_content: The text of the community post.
        community_guidelines: The community guidelines.
        
    Returns:
        A dictionary with moderation decision.
    """
    # Simplified logic
    approved = "spam" not in post_content.lower() and "scam" not in post_content.lower()
    
    return {
        "approved": approved,
        "requires_review": not approved,
        "concerns": [] if approved else ["Post may contain spam."],
        "recommendation": "Approve" if approved else "Reject",
    }


class CommunityAgent:
    def __init__(self):
        self._agent = LlmAgent(
            name="CommunityInteractionAgent",
            model=Gemini(
                model_id=os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp"),
                api_key=os.getenv("GOOGLE_API_KEY")
            ),
            instruction="""You are a helpful community management assistant.
            Your goal is to foster a positive, engaging, and safe community.
            Use your tools to help with event planning, neighbor introductions, content moderation,
            and communication.
            """,
            tools=[
                suggest_community_events_func,
                facilitate_neighbor_introduction_func,
                analyze_community_sentiment_func,
                generate_community_newsletter_func,
                moderate_community_post_func,
            ]
        )

    async def suggest_community_events(self, *args, **kwargs):
        return suggest_community_events_func(*args, **kwargs)

    async def facilitate_neighbor_introduction(self, *args, **kwargs):
        return facilitate_neighbor_introduction_func(*args, **kwargs)

    async def analyze_community_sentiment(self, *args, **kwargs):
        return analyze_community_sentiment_func(*args, **kwargs)

    async def generate_community_newsletter(self, *args, **kwargs):
        return generate_community_newsletter_func(*args, **kwargs)

    async def moderate_community_post(self, *args, **kwargs):
        return moderate_community_post_func(*args, **kwargs)
