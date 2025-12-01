"""
Example Integration Script
Shows how to use the agents in your application
"""

import asyncio
from agents import SecurityAgent, CommunityAgent, ElectionAgent, ProximityAgent


async def example_security_workflow():
    """Example: Complete security alert workflow"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Security Alert Workflow")
    print("="*60)
    
    agent = SecurityAgent()
    
    # Step 1: User reports an incident
    user_report = "There's a suspicious person trying car doors on Oak Street"
    print(f"\n📱 User Report: '{user_report}'")
    
    # Step 2: AI analyzes and structures the report
    alert = await agent.analyze_security_report(
        raw_report=user_report,
        reporter_location="Oak Street",
        community_context={"name": "Oak Street Community", "size": 120}
    )
    
    print(f"\n🤖 AI Analysis:")
    print(f"   Type: {alert.alert_type}")
    print(f"   Severity: {alert.severity}")
    print(f"   Immediate Response: {alert.requires_immediate_response}")
    
    # Step 3: Broadcast to community
    print(f"\n📢 Broadcasting to community...")
    print(f"   Alert: {alert.description}")
    print(f"   Actions:")
    for action in alert.recommended_actions:
        print(f"     • {action}")
    
    # Step 4: Generate briefing for leaders
    briefing = await agent.generate_community_briefing([alert], "1 hour")
    print(f"\n📊 Leader Briefing Generated:")
    print(briefing[:200] + "...")


async def example_community_engagement():
    """Example: Building community connections"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Community Engagement")
    print("="*60)
    
    agent = CommunityAgent()
    
    # Step 1: New resident joins
    print("\n👤 New Resident: Sarah")
    sarah_profile = {
        "interests": ["yoga", "organic gardening", "book clubs"],
        "skills": ["teaching", "event planning"],
        "looking_for": "like-minded neighbors"
    }
    
    # Step 2: Find matching neighbor
    print("\n👤 Existing Resident: Mike")
    mike_profile = {
        "interests": ["gardening", "sustainability", "community events"],
        "skills": ["carpentry", "composting"],
        "looking_for": "help starting a community garden"
    }
    
    # Step 3: AI facilitates introduction
    introduction = await agent.facilitate_neighbor_introduction(
        user1_profile=sarah_profile,
        user2_profile=mike_profile,
        proximity_meters=200
    )
    
    print(f"\n🤝 AI-Generated Introduction:")
    print(f"   {introduction['introduction_message']}")
    print(f"\n💡 Suggested Collaboration:")
    for idea in introduction['collaboration_ideas'][:2]:
        print(f"     • {idea}")
    
    # Step 4: Suggest community event
    print(f"\n🎉 AI Suggests Community Event:")
    events = await agent.suggest_community_events(
        community_profile={
            "size": 150,
            "demographics": "Mixed ages, families",
            "interests": ["gardening", "sustainability", "social"]
        },
        season="Spring",
        recent_events=[]
    )
    
    if events:
        event = events[0]
        print(f"   {event.title}")
        print(f"   {event.description}")
        print(f"   Expected: {event.estimated_attendees} attendees")


async def example_election_process():
    """Example: Democratic election process"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Community Election")
    print("="*60)
    
    agent = ElectionAgent()
    
    # Step 1: Candidate submits statement
    candidate_statement = """
    I've been part of this community for 8 years. As your leader, I will:
    1. Establish a monthly community newsletter
    2. Organize quarterly safety workshops
    3. Create a community emergency response team
    4. Hold transparent monthly meetings
    I believe in open communication and community-driven decisions.
    """
    
    print(f"\n📝 Candidate Statement Submitted")
    
    # Step 2: AI evaluates candidate
    evaluation = await agent.evaluate_candidate_statement(
        candidate_statement=candidate_statement,
        community_values=["transparency", "safety", "engagement"]
    )
    
    print(f"\n🤖 AI Evaluation:")
    print(f"   Overall Score: {evaluation['overall_score']:.1f}/100")
    print(f"   Strengths:")
    for strength in evaluation['strengths'][:2]:
        print(f"     ✓ {strength}")
    
    # Step 3: Generate voter guide
    print(f"\n📋 Generating Voter Guide...")
    print(f"   Summary: {evaluation['summary']}")


async def example_proximity_features():
    """Example: Location-based recommendations"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Proximity-Based Features")
    print("="*60)
    
    agent = ProximityAgent()
    
    # Step 1: User opens app
    user_location = (40.7128, -74.0060)
    user_interests = ["community events", "local services", "safety"]
    
    print(f"\n📍 User Location: {user_location}")
    print(f"🎯 User Interests: {', '.join(user_interests)}")
    
    # Step 2: Find nearby items
    nearby_items = [
        {
            "type": "event",
            "title": "Neighborhood Watch Meeting",
            "description": "Monthly safety meeting",
            "latitude": 40.7135,
            "longitude": -74.0065
        },
        {
            "type": "service",
            "title": "Community Center",
            "description": "Free WiFi, meeting rooms",
            "latitude": 40.7140,
            "longitude": -74.0070
        },
        {
            "type": "event",
            "title": "Weekend Farmers Market",
            "description": "Local produce and crafts",
            "latitude": 40.7125,
            "longitude": -74.0055
        }
    ]
    
    # Step 3: AI generates personalized recommendations
    recommendations = await agent.generate_proximity_recommendations(
        user_location=user_location,
        user_interests=user_interests,
        nearby_items=nearby_items,
        max_distance_km=1.0
    )
    
    print(f"\n🎯 AI Recommendations:")
    for i, rec in enumerate(recommendations[:3], 1):
        print(f"\n   {i}. {rec.title}")
        print(f"      Distance: {rec.distance_meters:.0f}m")
        print(f"      Relevance: {rec.relevance_score:.0%}")
        print(f"      Action: {rec.action_items[0] if rec.action_items else 'Learn more'}")


async def example_complete_scenario():
    """Example: Complete day-in-the-life scenario"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Complete Scenario - A Day in the Community")
    print("="*60)
    
    security_agent = SecurityAgent()
    community_agent = CommunityAgent()
    
    # Morning: Security alert
    print("\n🌅 8:00 AM - Security Alert")
    alert = await security_agent.analyze_security_report(
        raw_report="Package theft reported on Main Street",
        reporter_location="Main Street",
        community_context={"name": "Main Street", "size": 100}
    )
    print(f"   Alert: {alert.alert_type} ({alert.severity})")
    
    # Afternoon: Community post
    print("\n☀️ 2:00 PM - Community Post")
    post = "Hey neighbors! Planning a BBQ this Saturday. All welcome!"
    moderation = await community_agent.moderate_community_post(
        post_content=post,
        community_guidelines="Be respectful, family-friendly, no spam"
    )
    print(f"   Post Status: {'✅ Approved' if moderation['approved'] else '❌ Rejected'}")
    
    # Evening: Event suggestion
    print("\n🌆 6:00 PM - Event Planning")
    events = await community_agent.suggest_community_events(
        community_profile={"size": 100, "interests": ["social", "safety"]},
        season="Summer",
        recent_events=["BBQ"]
    )
    if events:
        print(f"   Suggested: {events[0].title}")
    
    # Night: Daily briefing
    print("\n🌙 10:00 PM - Daily Briefing")
    briefing = await security_agent.generate_community_briefing([alert], "24 hours")
    print(f"   Briefing generated for community leaders")
    
    print("\n✅ Complete day cycle demonstrated!")


async def main():
    """Run all examples"""
    print("\n" + "🌟"*30)
    print("  COMMUNITY SECURITY PLATFORM")
    print("  Integration Examples")
    print("🌟"*30)
    
    try:
        # Run examples
        await example_security_workflow()
        await example_community_engagement()
        await example_election_process()
        await example_proximity_features()
        await example_complete_scenario()
        
        print("\n" + "="*60)
        print("✨ All Examples Completed Successfully!")
        print("="*60)
        
        print("\n💡 Integration Tips:")
        print("   1. Use these patterns in your mobile/web app")
        print("   2. Add error handling for production")
        print("   3. Implement caching for frequently used data")
        print("   4. Add user authentication before deployment")
        print("   5. Monitor API usage and costs")
        
        print("\n📚 Next Steps:")
        print("   • Review agent code in agents/ directory")
        print("   • Check API docs at http://localhost:8000/docs")
        print("   • Customize agents for your community needs")
        print("   • Deploy to production when ready")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure:")
        print("   1. GOOGLE_API_KEY is set in .env")
        print("   2. All dependencies are installed")
        print("   3. You have internet connection")


if __name__ == "__main__":
    asyncio.run(main())
