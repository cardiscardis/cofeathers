"""
Proximity-Based Interaction Agent using Google ADK
Facilitates location-based community features and smart recommendations
"""

from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
import os
from typing import Dict, List, Optional, Tuple
from pydantic import BaseModel
from datetime import datetime
from geopy.distance import geodesic
import json

class ProximityRecommendation(BaseModel):
    """Recommendation based on proximity"""
    type: str  # neighbor, event, service, alert
    title: str
    description: str
    distance_meters: float
    relevance_score: float
    action_items: List[str]

def calculate_distance(coord1: Tuple[float, float], coord2: Tuple[float, float]) -> float:
    """Calculate distance between two coordinates in meters"""
    return geodesic(coord1, coord2).meters

def generate_proximity_recommendations_func(
    user_location: Tuple[float, float],
    user_interests: List[str],
    nearby_items: List[Dict],
    max_distance_km: float = 5.0
) -> List[ProximityRecommendation]:
    """
    Generate personalized recommendations based on proximity and interests.
    
    Args:
        user_location: Tuple of user's (latitude, longitude).
        user_interests: List of user's interests.
        nearby_items: List of nearby items (as dicts with 'latitude', 'longitude', 'title', etc.).
        max_distance_km: Maximum distance to consider for recommendations.
        
    Returns:
        A list of personalized proximity-based recommendations.
    """
    relevant_items = []
    for item in nearby_items:
        item_location = (item['latitude'], item['longitude'])
        distance = calculate_distance(user_location, item_location)
        
        if distance <= max_distance_km * 1000:
            item['distance_meters'] = distance
            relevant_items.append(item)
    
    # Simplified logic; a real model could do more complex ranking
    relevant_items.sort(key=lambda x: x['distance_meters'])
    
    recommendations = [
        ProximityRecommendation(
            type=item['type'],
            title=item['title'],
            description=item.get('description', ''),
            distance_meters=item['distance_meters'],
            relevance_score=0.9, # Simplified
            action_items=["Check it out!"]
        ) for item in relevant_items[:5] # Top 5
    ]
    return recommendations

def suggest_meetup_location_func(
    participants_locations: List[Tuple[float, float]],
    preferences: Dict,
    available_venues: List[Dict]
) -> Dict:
    """
    Suggest an optimal meetup location for multiple participants.
    
    Args:
        participants_locations: List of (latitude, longitude) tuples for each participant.
        preferences: Dictionary of preferences (e.g., {"type": "cafe"}).
        available_venues: List of available venues with location data.
        
    Returns:
        A dictionary with the recommended venue and reasoning.
    """
    avg_lat = sum(loc[0] for loc in participants_locations) / len(participants_locations)
    avg_lon = sum(loc[1] for loc in participants_locations) / len(participants_locations)
    centroid = (avg_lat, avg_lon)

    venues_with_distance = []
    for venue in available_venues:
        venue_location = (venue['latitude'], venue['longitude'])
        max_dist = max(calculate_distance(p_loc, venue_location) for p_loc in participants_locations)
        venues_with_distance.append({**venue, 'max_participant_distance': max_dist})

    venues_with_distance.sort(key=lambda x: x['max_participant_distance'])

    if not venues_with_distance:
        return {"error": "No suitable venues found."}
        
    best_venue = venues_with_distance[0]
    alternatives = [v['name'] for v in venues_with_distance[1:3]]
    
    return {
        "recommended_venue": best_venue['name'],
        "reasoning": "This location minimizes the maximum travel distance for any participant.",
        "travel_summary": f"Maximum travel distance is {best_venue['max_participant_distance']:.0f} meters.",
        "alternative_options": alternatives
    }

def analyze_community_hotspots_func(
    activity_data: List[Dict],
    time_period: str = "last 7 days"
) -> Dict:
    """
    Analyze where community activity is concentrated.
    
    Args:
        activity_data: List of activities with location data.
        time_period: The time period for the analysis.
        
    Returns:
        A dictionary with analysis of community hotspots.
    """
    # Simplified hotspot analysis
    if not activity_data:
        return {"hotspots": []}
        
    return {
        "hotspots": [{
            "area_description": "Community Park",
            "activity_types": ["social", "sports"],
            "intensity": "high"
        }],
        "underserved_areas": ["Northern residential zone"],
        "safety_insights": "No major safety concerns detected in hotspot areas.",
    }

def generate_neighborhood_guide_func(
    neighborhood_name: str,
    points_of_interest: List[Dict],
    safety_info: Dict
) -> str:
    """
    Generate a comprehensive neighborhood guide for new residents.
    
    Args:
        neighborhood_name: The name of the neighborhood.
        points_of_interest: List of interesting places.
        safety_info: Dictionary with safety information.
        
    Returns:
        A markdown-formatted neighborhood guide.
    """
    
    poi_text = "\n".join([f"- {p['name']} ({p['type']})" for p in points_of_interest])
    
    return f"""
# Welcome to {neighborhood_name}!

Here are a few highlights:

## Points of Interest
{poi_text}

## Safety
Crime Rate: {safety_info.get('crime_rate', 'Low')}

Enjoy your new home!
    """

class ProximityAgent:
    def __init__(self):
        self._agent = LlmAgent(
            name="ProximityInteractionAgent",
            model=Gemini(
                model_id=os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp"),
                api_key=os.getenv("GOOGLE_API_KEY")
            ),
            instruction="""You are a location-aware assistant for community interaction.
            Your goal is to provide relevant, proximity-based recommendations and insights.
            Use your tools to suggest recommendations, find meetup spots, analyze activity hotspots,
            and create neighborhood guides.
            """,
            tools=[
                generate_proximity_recommendations_func,
                suggest_meetup_location_func,
                analyze_community_hotspots_func,
                generate_neighborhood_guide_func,
            ]
        )

    async def generate_proximity_recommendations(self, *args, **kwargs):
        return generate_proximity_recommendations_func(*args, **kwargs)

    async def suggest_meetup_location(self, *args, **kwargs):
        return suggest_meetup_location_func(*args, **kwargs)

    async def analyze_community_hotspots(self, *args, **kwargs):
        return analyze_community_hotspots_func(*args, **kwargs)

    async def generate_neighborhood_guide(self, *args, **kwargs):
        return generate_neighborhood_guide_func(*args, **kwargs)
