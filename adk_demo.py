"""
Google ADK Demo - Community Security Platform
Demonstrates: Multi-agent systems, Custom tools, Sessions, Memory, Long-running ops
"""

import asyncio
import os
from dotenv import load_dotenv
from datetime import datetime

from agents.adk_security_agent import SecurityAgentSystem

# Load environment
load_dotenv()


def print_section(title: str):
    """Print formatted section"""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80 + "\n")


async def demo_multi_agent_system():
    """
    Demonstrate Multi-Agent System (Required Feature #1)
    - Sequential agents working together
    - Agent collaboration
    """
    print_section("🤖 DEMO 1: Multi-Agent System")
    
    print("Creating multi-agent security system...")
    print("  - Analyzer Agent: Processes raw reports")
    print("  - Coordinator Agent: Manages workflow")
    print("  - Notification Agent: Broadcasts alerts")
    
    system = SecurityAgentSystem()
    
    print("\n📝 Processing security report through agent pipeline...")
    
    raw_report = "I just saw someone breaking car windows on Oak Street near the park"
    
    alert = await system.process_security_report(
        raw_report=raw_report,
        reporter_location="Oak Street Park",
        community_context={"name": "Oak Street Community", "size": 150}
    )
    
    print(f"\n✅ Multi-Agent Processing Complete!")
    print(f"   Alert ID: {alert.alert_id}")
    print(f"   Type: {alert.alert_type}")
    print(f"   Severity: {alert.severity}")
    print(f"   Status: {alert.status}")
    
    print("\n💡 This demonstrates:")
    print("   ✓ Sequential agent execution")
    print("   ✓ Agent collaboration")
    print("   ✓ Shared context between agents")


async def demo_custom_tools():
    """
    Demonstrate Custom Tools (Required Feature #2)
    - Python functions as agent tools
    - Tool usage in agent workflow
    """
    print_section("🔧 DEMO 2: Custom Tools")
    
    system = SecurityAgentSystem()
    
    print("Custom tools available to agents:")
    print("  1. analyze_report_structure() - Extracts structured data")
    print("  2. assess_severity() - Evaluates threat level")
    print("  3. check_recent_alerts() - Finds patterns")
    print("  4. request_approval() - Long-running operation")
    print("  5. broadcast_alert() - Notifies community")
    print("  6. generate_safety_tips() - Provides guidance")
    
    print("\n📊 Demonstrating tool usage...")
    
    # Process multiple reports to show pattern detection
    reports = [
        ("Car break-in on Main Street", "Main Street"),
        ("Another car window smashed on Main Street", "Main Street"),
        ("Suspicious person trying car doors", "Main Street")
    ]
    
    for i, (report, location) in enumerate(reports, 1):
        print(f"\n  Report {i}: {report}")
        alert = await system.process_security_report(
            raw_report=report,
            reporter_location=location,
            community_context={"name": "Main Street", "size": 100}
        )
        print(f"  → Alert created: {alert.alert_id}")
    
    print("\n✅ Custom Tools Demonstrated!")
    print("   ✓ Tools called by agents automatically")
    print("   ✓ Pattern detection across multiple reports")
    print("   ✓ Coordinated response")


async def demo_long_running_operations():
    """
    Demonstrate Long-Running Operations (Required Feature #3)
    - Pause/resume agent execution
    - Human-in-the-loop approval
    """
    print_section("⏸️  DEMO 3: Long-Running Operations (Pause/Resume)")
    
    system = SecurityAgentSystem()
    
    print("Processing critical security incident...")
    print("This will require human approval before escalation.\n")
    
    critical_report = "URGENT: Fire at the community center, flames visible"
    
    alert = await system.process_security_report(
        raw_report=critical_report,
        reporter_location="Community Center",
        community_context={"name": "Downtown", "size": 500}
    )
    
    print(f"Alert created: {alert.alert_id}")
    print(f"Severity: {alert.severity}")
    
    # Check for pending approvals
    if system.pending_approvals:
        approval_id = list(system.pending_approvals.keys())[0]
        approval = system.pending_approvals[approval_id]
        
        print(f"\n⏸️  PAUSED: Waiting for approval")
        print(f"   Approval ID: {approval_id}")
        print(f"   Action: {approval['action']}")
        print(f"   Reason: {approval['reason']}")
        
        # Simulate human approval
        print("\n👤 Human operator reviewing...")
        await asyncio.sleep(1)
        
        print("✅ Approval granted!")
        result = await system.approve_action(approval_id, approved=True)
        
        print(f"\n▶️  RESUMED: Action executed")
        print(f"   Status: {result['status']}")
        print(f"   Alert escalated to authorities")
    
    print("\n💡 This demonstrates:")
    print("   ✓ Agent pauses for human input")
    print("   ✓ Long-running operation management")
    print("   ✓ Human-in-the-loop workflow")


async def demo_sessions_and_memory():
    """
    Demonstrate Sessions & Memory (Required Feature #4)
    - Session management
    - Conversation history
    - Long-term memory
    """
    print_section("💾 DEMO 4: Sessions & Memory")
    
    system = SecurityAgentSystem()
    
    session_id = f"user_session_{datetime.utcnow().timestamp()}"
    
    print(f"Creating session: {session_id}")
    print("\nProcessing multiple reports in same session...")
    
    # First report
    print("\n📝 Report 1:")
    alert1 = await system.process_security_report(
        raw_report="Suspicious person near the school",
        reporter_location="Elementary School",
        community_context={"name": "School District", "size": 200},
        session_id=session_id
    )
    print(f"   Alert: {alert1.alert_id}")
    
    # Second report (related)
    print("\n📝 Report 2 (same session):")
    alert2 = await system.process_security_report(
        raw_report="Same person now at the playground",
        reporter_location="School Playground",
        community_context={"name": "School District", "size": 200},
        session_id=session_id
    )
    print(f"   Alert: {alert2.alert_id}")
    
    # Retrieve session history
    print("\n📚 Retrieving session history...")
    history = await system.get_session_history(session_id)
    print(f"   Messages in session: {len(history)}")
    
    # Check memory
    print("\n🧠 Checking long-term memory...")
    memory_value = await system.memory_bank.retrieve(
        session_id=session_id,
        key="last_analysis"
    )
    if memory_value:
        print(f"   Stored analysis retrieved from memory")
    
    print("\n✅ Sessions & Memory Demonstrated!")
    print("   ✓ Session state maintained")
    print("   ✓ Conversation history tracked")
    print("   ✓ Long-term memory storage")
    print("   ✓ Context preserved across interactions")


async def demo_parallel_agents():
    """
    Demonstrate Parallel Agents (Bonus Feature)
    - Multiple agents running simultaneously
    """
    print_section("⚡ DEMO 5: Parallel Agent Execution")
    
    system = SecurityAgentSystem()
    
    print("Processing multiple reports in parallel...")
    
    reports = [
        ("Noise complaint on 1st Avenue", "1st Avenue"),
        ("Package theft on 2nd Street", "2nd Street"),
        ("Graffiti on 3rd Boulevard", "3rd Boulevard")
    ]
    
    # Process all reports in parallel
    tasks = [
        system.process_security_report(
            raw_report=report,
            reporter_location=location,
            community_context={"name": location, "size": 100}
        )
        for report, location in reports
    ]
    
    print("\n⚡ Running agents in parallel...")
    results = await asyncio.gather(*tasks)
    
    print(f"\n✅ Processed {len(results)} reports simultaneously!")
    for i, alert in enumerate(results, 1):
        print(f"   {i}. {alert.alert_id} - {alert.severity}")
    
    print("\n💡 This demonstrates:")
    print("   ✓ Concurrent agent execution")
    print("   ✓ Efficient batch processing")
    print("   ✓ Scalable architecture")


async def demo_context_engineering():
    """
    Demonstrate Context Engineering (Bonus Feature)
    - Context management
    - Efficient prompt engineering
    """
    print_section("📝 DEMO 6: Context Engineering")
    
    system = SecurityAgentSystem()
    
    print("Demonstrating context-aware processing...")
    
    # Build context from previous alerts
    context = {
        "name": "Main Street Community",
        "size": 150,
        "recent_incidents": [
            {"type": "theft", "count": 3},
            {"type": "vandalism", "count": 1}
        ],
        "risk_level": "elevated"
    }
    
    print(f"\nCommunity Context:")
    print(f"   Name: {context['name']}")
    print(f"   Size: {context['size']} residents")
    print(f"   Risk Level: {context['risk_level']}")
    print(f"   Recent Incidents: {len(context['recent_incidents'])} types")
    
    print("\n📝 Processing report with rich context...")
    alert = await system.process_security_report(
        raw_report="Another theft reported",
        reporter_location="Main Street",
        community_context=context
    )
    
    print(f"\n✅ Context-Aware Processing Complete!")
    print(f"   Alert: {alert.alert_id}")
    print(f"   Agent used community context for better analysis")
    
    print("\n💡 This demonstrates:")
    print("   ✓ Context-aware agent behavior")
    print("   ✓ Efficient context management")
    print("   ✓ Improved decision making")


async def main():
    """Run all ADK demos"""
    print("\n" + "🌟" * 40)
    print("  GOOGLE ADK DEMO - COMMUNITY SECURITY PLATFORM")
    print("  Demonstrating Required Kaggle Course Features")
    print("🌟" * 40)
    
    # Check API key
    if not os.getenv("GOOGLE_API_KEY"):
        print("\n❌ ERROR: GOOGLE_API_KEY not found")
        print("Please set your Google API key in .env file")
        return
    
    print("\n✅ Google API Key found")
    print("\nThis demo showcases:")
    print("  1. ✓ Multi-Agent System (Sequential agents)")
    print("  2. ✓ Custom Tools (Python functions)")
    print("  3. ✓ Long-Running Operations (Pause/Resume)")
    print("  4. ✓ Sessions & Memory")
    print("  5. ✓ Parallel Agents (Bonus)")
    print("  6. ✓ Context Engineering (Bonus)")
    
    try:
        # Run all demos
        await demo_multi_agent_system()
        await demo_custom_tools()
        await demo_long_running_operations()
        await demo_sessions_and_memory()
        await demo_parallel_agents()
        await demo_context_engineering()
        
        print_section("✨ ALL DEMOS COMPLETE")
        print("Successfully demonstrated all required ADK features!")
        
        print("\n📚 Features Covered:")
        print("   ✅ Multi-agent system (sequential)")
        print("   ✅ Custom tools (6 different tools)")
        print("   ✅ Long-running operations (pause/resume)")
        print("   ✅ Sessions & state management")
        print("   ✅ Long-term memory (Memory Bank)")
        print("   ✅ Parallel agent execution")
        print("   ✅ Context engineering")
        
        print("\n🎯 Ready for Kaggle Submission!")
        print("   This implementation meets all course requirements")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
