"""
Demo script showcasing Google ADK agents in action
Run this to see the agents working with real AI
"""

import asyncio
import os
from dotenv import load_dotenv
from datetime import datetime

from agents.adk_security_agent import SecurityAgentSystem, SecurityAlert
from agents.community_agent import CommunityAgent
from agents.election_agent import ElectionAgent, CandidateProfile
from agents.proximity_agent import ProximityAgent
from google.adk.runners import InMemoryRunner

# Load environment variables
load_dotenv()


def print_section(title: str):
    """Print a formatted section header"""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80 + "\n")


async def demo_security_agent():
    """Demonstrate Security Agent capabilities"""
    print_section("🚨 SECURITY AGENT DEMO")
    
    system = SecurityAgentSystem()
    
    # Test 1: Analyze a security report using the full multi-agent system
    print("📝 Test 1: Processing unstructured security report with the multi-agent system...")
    raw_report = "I just saw someone breaking into a car on Main Street near the park. They're wearing a black hoodie."
    
    # The new `process_security_report` now orchestrates the full analysis,
    # coordination, and notification workflow.
    result_summary = await system.process_security_report(
        raw_report=raw_report,
        reporter_location="Main Street Park",
        community_context={"name": "Main Street Community", "size": 150}
    )
    
    print(f"\n✅ Multi-Agent System Processing Complete. Final Summary:")
    print(result_summary)


async def demo_community_agent():
    """Demonstrate Community Agent capabilities"""
    print_section("🏘️ COMMUNITY AGENT DEMO")
    
    agent = CommunityAgent()
    
    # Test 1: Suggest community events
    print("🎉 Test 1: Generating community event suggestions...")
    
    community_profile = {
        "size": 200,
        "demographics": "Mixed families and young professionals",
        "interests": ["outdoor activities", "safety", "social gatherings"]
    }
    
    events = await agent.suggest_community_events(
        community_profile=community_profile,
        season="Summer",
        recent_events=["Block Party", "Safety Workshop"]
    )
    
    print(f"\n✅ Generated {len(events)} Event Suggestions:\n")
    for i, event in enumerate(events, 1):
        print(f"{i}. {event.title} ({event.event_type})")
        print(f"   {event.description}")
        print(f"   When: {event.suggested_date}")
        print(f"   Where: {event.suggested_location}")
        print(f"   Expected: {event.estimated_attendees} attendees")
        print(f"   Resources: {', '.join(event.required_resources)}\n")
    
    # Test 2: Facilitate neighbor introduction
    print("👋 Test 2: Facilitating neighbor introduction...")
    
    user1 = {
        "interests": ["gardening", "cooking", "community safety"],
        "skills": ["carpentry", "first aid"],
        "looking_for": "neighbors to organize a community garden"
    }
    
    user2 = {
        "interests": ["gardening", "sustainability", "outdoor activities"],
        "skills": ["landscaping", "composting"],
        "looking_for": "people interested in sustainable living"
    }
    
    introduction = await agent.facilitate_neighbor_introduction(
        user1_profile=user1,
        user2_profile=user2,
        proximity_meters=150
    )
    
    print(f"\n✅ Neighbor Introduction Generated:\n")
    print(f"Message: {introduction['introduction_message']}\n")
    print(f"Common Interests: {', '.join(introduction['common_interests'])}\n")
    print(f"Conversation Starters:")
    for starter in introduction['conversation_starters']:
        print(f"  - {starter}")
    print(f"\nCollaboration Ideas:")
    for idea in introduction['collaboration_ideas']:
        print(f"  - {idea}")
    
    # Test 3: Moderate a post
    print("\n🛡️ Test 3: Moderating community post...")
    
    post = "Hey neighbors! I'm organizing a BBQ this Saturday at 2pm in the park. Everyone's welcome! Bring your favorite dish to share."
    guidelines = "Be respectful, no hate speech, no spam, family-friendly content"
    
    moderation = await agent.moderate_community_post(post, guidelines)
    
    print(f"\n✅ Moderation Result:")
    print(f"   Approved: {moderation['approved']}")
    print(f"   Requires Review: {moderation['requires_review']}")
    print(f"   Recommendation: {moderation['recommendation']}")
    if moderation['concerns']:
        print(f"   Concerns: {', '.join(moderation['concerns'])}")


async def demo_election_agent():
    """Demonstrate Election Agent capabilities"""
    print_section("🗳️ ELECTION AGENT DEMO")
    
    agent = ElectionAgent()
    
    # Test 1: Evaluate candidate statement
    print("📋 Test 1: Evaluating candidate statement...")
    
    statement = """I've lived in this community for 10 years and have seen it grow. 
    As your community leader, I will focus on three priorities: 
    1) Improving our neighborhood watch program with better communication tools
    2) Organizing monthly community events to strengthen our bonds
    3) Working with local authorities to improve street lighting and safety
    I believe in transparent leadership and will hold monthly town halls."""
    
    evaluation = await agent.evaluate_candidate_statement(
        candidate_statement=statement,
        community_values=["safety", "transparency", "community engagement"]
    )
    
    print(f"\n✅ Candidate Evaluation:")
    print(f"   Overall Score: {evaluation['overall_score']:.1f}/100")
    print(f"   Clarity: {evaluation['clarity_score']:.1f}/10")
    print(f"   Values Alignment: {evaluation['values_alignment_score']:.1f}/10")
    print(f"   Feasibility: {evaluation['feasibility_score']:.1f}/10")
    print(f"   Leadership: {evaluation['leadership_score']:.1f}/10")
    print(f"\n   Strengths:")
    for strength in evaluation['strengths']:
        print(f"     ✓ {strength}")
    if evaluation['concerns']:
        print(f"\n   Concerns:")
        for concern in evaluation['concerns']:
            print(f"     ⚠ {concern}")
    print(f"\n   Summary: {evaluation['summary']}")
    
    # Test 2: Generate election announcement
    print("\n📢 Test 2: Generating election announcement...")
    
    announcement = await agent.generate_election_announcement(
        election_type="Community Leadership Election",
        positions=["Main Leader", "Vice Leader"],
        start_date=datetime(2024, 6, 1),
        end_date=datetime(2024, 6, 7),
        community_name="Main Street Community"
    )
    
    print(f"\n✅ Election Announcement:\n")
    print(announcement)


async def demo_proximity_agent():
    """Demonstrate Proximity Agent capabilities"""
    print_section("📍 PROXIMITY AGENT DEMO")
    
    agent = ProximityAgent()
    
    # Test 1: Generate proximity recommendations
    print("🎯 Test 1: Generating proximity-based recommendations...")
    
    user_location = (40.7128, -74.0060)  # Example: New York coordinates
    user_interests = ["community events", "safety", "local services"]
    
    nearby_items = [
        {
            "type": "event",
            "title": "Community BBQ",
            "description": "Annual summer BBQ at the park",
            "latitude": 40.7138,
            "longitude": -74.0070
        },
        {
            "type": "alert",
            "title": "Safety Alert",
            "description": "Increased police presence due to recent incidents",
            "latitude": 40.7125,
            "longitude": -74.0055
        },
        {
            "type": "service",
            "title": "Community Center",
            "description": "Free WiFi and meeting rooms available",
            "latitude": 40.7140,
            "longitude": -74.0065
        }
    ]
    
    recommendations = await agent.generate_proximity_recommendations(
        user_location=user_location,
        user_interests=user_interests,
        nearby_items=nearby_items,
        max_distance_km=2.0
    )
    
    print(f"\n✅ Generated {len(recommendations)} Recommendations:\n")
    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. {rec.title} ({rec.type})")
        print(f"   Distance: {rec.distance_meters:.0f}m")
        print(f"   Relevance: {rec.relevance_score:.2f}")
        print(f"   {rec.description}")
        print(f"   Actions:")
        for action in rec.action_items:
            print(f"     → {action}")
        print()
    
    # Test 2: Suggest meetup location
    print("📌 Test 2: Suggesting optimal meetup location...")
    
    participants = [
        (40.7128, -74.0060),
        (40.7150, -74.0080),
        (40.7110, -74.0050)
    ]
    
    venues = [
        {
            "name": "Central Park",
            "type": "park",
            "latitude": 40.7130,
            "longitude": -74.0065
        },
        {
            "name": "Community Center",
            "type": "indoor",
            "latitude": 40.7140,
            "longitude": -74.0070
        },
        {
            "name": "Coffee Shop",
            "type": "cafe",
            "latitude": 40.7125,
            "longitude": -74.0058
        }
    ]
    
    suggestion = await agent.suggest_meetup_location(
        participants_locations=participants,
        preferences={"type": "outdoor", "accessibility": "high"},
        available_venues=venues
    )
    
    print(f"\n✅ Meetup Location Suggestion:")
    print(f"   Recommended: {suggestion['recommended_venue']}")
    print(f"   Reasoning: {suggestion['reasoning']}")
    print(f"   Travel Summary: {suggestion['travel_summary']}")
    print(f"   Alternatives: {', '.join(suggestion['alternative_options'])}")


async def main():
    """Run all demos"""
    print("\n" + "🌟" * 40)
    print("  COMMUNITY SECURITY PLATFORM - GOOGLE ADK DEMO")
    print("🌟" * 40)
    
    # Check for API key
    if not os.getenv("GOOGLE_API_KEY"):
        print("\n❌ ERROR: GOOGLE_API_KEY not found in environment variables")
        print("Please create a .env file with your Google API key:")
        print("GOOGLE_API_KEY=your_api_key_here")
        return
    
    print("\n✅ Google API Key found. Starting demos...\n")
    
    try:
        # Run all demos
        await demo_security_agent()
        await demo_community_agent()
        await demo_election_agent()
        await demo_proximity_agent()
        
        print_section("✨ DEMO COMPLETE")
        print("All agents demonstrated successfully!")
        print("\nNext steps:")
        print("1. Run 'python main.py' to start the FastAPI server")
        print("2. Visit http://localhost:8000/docs for API documentation")
        print("3. Integrate these agents into your mobile/web application")
        
    except Exception as e:
        print(f"\n❌ Error during demo: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
