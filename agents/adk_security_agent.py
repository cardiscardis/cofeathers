"""
Security Agent using Google ADK
Multi-agent system with custom tools and long-running operations
"""

from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.sessions import InMemorySessionService
from google.adk.tools import AgentTool, ToolContext
from typing import Dict, List, Optional
from pydantic import BaseModel
from datetime import datetime
import json
import os
from google.genai import types


class SecurityAlert(BaseModel):
    """Structured security alert"""
    alert_id: str
    alert_type: str
    severity: str
    location: str
    description: str
    recommended_actions: List[str]
    requires_immediate_response: bool
    confidence_score: float
    timestamp: str
    status: str = "pending"


class SecurityAgentSystem:
    """
    ADK-based multi-agent security system
    Features: Multi-agent, Custom Tools, Sessions, Memory, Long-running ops
    """
    
    def __init__(self, api_key: Optional[str] = None, model_id: str = "gemini-2.0-flash-exp"):
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        self.model_id = model_id
        self.model = Gemini(model_id=model_id, api_key=self.api_key)
        
        # Initialize agents
        self.analyzer_agent = self._create_analyzer_agent()
        self.coordinator_agent = self._create_coordinator_agent()
        self.notification_agent = self._create_notification_agent()
        
        # Initialize the chief agent that orchestrates the others
        self.chief_agent = self._create_chief_agent()
        self.chief_agent_runner = InMemoryRunner(agent=self.chief_agent, app_name=self.chief_agent.name)
        
        # Session management
        self.session_service = self.chief_agent_runner.session_service
        
        # Alert storage
        self.alerts: Dict[str, SecurityAlert] = {}
        self.pending_approvals: Dict[str, Dict] = {}
    
    def _create_chief_agent(self) -> LlmAgent:
        """Create the main agent that orchestrates the other agents."""
        
        # Use AgentTool to wrap other agents as tools
        analyzer_tool = AgentTool(
            agent=self.analyzer_agent,
        )
        
        coordinator_tool = AgentTool(
            agent=self.coordinator_agent,
        )
        
        notification_tool = AgentTool(
            agent=self.notification_agent,
        )
        
        return LlmAgent(
            name="ChiefOfSecurity",
            model=self.model,
            instruction="""You are the Chief of Security for a community. Your job is to:
            1. Take a raw security report from a community member.
            2. Use the SecurityAnalyzerTool to understand and structure the report.
            3. Based on the analysis, use the SecurityCoordinatorTool to coordinate a response.
            4. If necessary, use the NotificationTool to inform the community.
            5. Return a final summary of the actions taken.
            """,
            tools=[analyzer_tool, coordinator_tool, notification_tool]
        )
    
    def _create_analyzer_agent(self) -> LlmAgent:
        """Agent that analyzes security reports"""
        
        def analyze_report_structure(raw_report: str, location: str) -> Dict:
            """
            Analyze a raw security report and extract structured information.
            
            Args:
                raw_report: The unstructured text from the user
                location: Location where the report was made
            
            Returns:
                Structured alert data
            """
            # This tool will be called by the agent
            return {
                "raw_report": raw_report,
                "location": location,
                "timestamp": datetime.utcnow().isoformat()
            }
        
        def assess_severity(alert_type: str, description: str) -> str:
            """
            Assess the severity level of a security incident.
            
            Args:
                alert_type: Type of security incident
                description: Description of the incident
            
            Returns:
                Severity level: Low, Medium, High, or Critical
            """
            # Severity assessment logic
            critical_keywords = ["fire", "weapon", "assault", "emergency"]
            high_keywords = ["break-in", "theft", "suspicious person", "vandalism"]
            
            text = f"{alert_type} {description}".lower()
            
            if any(kw in text for kw in critical_keywords):
                return "Critical"
            elif any(kw in text for kw in high_keywords):
                return "High"
            elif "noise" in text or "parking" in text:
                return "Low"
            else:
                return "Medium"
        
        return LlmAgent(
            name="SecurityAnalyzerTool",
            model=self.model,
            instruction="""You are a security analysis expert. Your role is to:
            1. Analyze raw security reports from community members
            2. Extract structured information (type, location, severity)
            3. Assess the threat level
            4. Recommend appropriate actions
            
            Use the analyze_report_structure and assess_severity tools to process reports.
            Always provide clear, actionable recommendations.""",
            tools=[analyze_report_structure, assess_severity]
        )
    
    def _create_coordinator_agent(self) -> LlmAgent:
        """Agent that coordinates responses and manages workflow"""
        
        def check_recent_alerts(location: str, hours: int = 24) -> List[Dict]:
            """
            Check for recent alerts in the same area.
            
            Args:
                location: Location to check
                hours: Number of hours to look back
            
            Returns:
                List of recent alerts
            """
            recent = []
            cutoff = datetime.utcnow().timestamp() - (hours * 3600)
            
            for alert in self.alerts.values():
                if (alert.location.lower() in location.lower() and 
                    datetime.fromisoformat(alert.timestamp).timestamp() > cutoff):
                    recent.append({
                        "type": alert.alert_type,
                        "severity": alert.severity,
                        "time": alert.timestamp
                    })
            
            return recent
        
        def request_approval(alert_id: str, action: str, reason: str) -> str:
            """
            Request human approval for a critical action (long-running operation).
            
            Args:
                alert_id: ID of the alert
                action: Action requiring approval
                reason: Reason for the action
            
            Returns:
                Approval request ID
            """
            approval_id = f"approval_{len(self.pending_approvals)}"
            self.pending_approvals[approval_id] = {
                "alert_id": alert_id,
                "action": action,
                "reason": reason,
                "status": "pending",
                "timestamp": datetime.utcnow().isoformat()
            }
            return approval_id
        
        def assess_threat_level(
            alert_json: str,
            recent_alerts_json: str
        ) -> Dict:
            """
            Assess if there's a pattern or escalating threat based on recent alerts
            """
            alert = json.loads(alert_json)
            recent_alerts = json.loads(recent_alerts_json)
            
            if not recent_alerts:
                return {
                    "pattern_detected": False,
                    "threat_assessment": "Isolated incident",
                    "recommendations": []
                }
            
            # This would in reality be a more complex prompt, but for now we are porting the logic
            # from the other agent.
            recent_context = "\n".join([
                f"- {a['alert_type']} ({a['severity']}) at {a['location']} on {a['timestamp']}"
                for a in recent_alerts[-10:]  # Last 10 alerts
            ])
            
            # Simplified logic, in a real scenario this might call another agent or a model
            if len(recent_alerts) > 3:
                return {
                    "pattern_detected": True,
                    "threat_assessment": "Potential pattern detected. Multiple incidents in a short period.",
                    "recommendations": ["Increase patrols in the area.", "Advise residents to be vigilant."]
                }
            
            return {
                "pattern_detected": False,
                "threat_assessment": "Isolated incident",
                "recommendations": []
            }

        def generate_community_briefing(
            alerts_json: str,
            time_period: str = "24 hours"
        ) -> str:
            """
            Generate a natural language briefing for community leaders
            """
            alerts = json.loads(alerts_json)
            if not alerts:
                return f"No security incidents reported in the last {time_period}."
            
            alerts_summary = "\n".join([
                f"- {datetime.fromisoformat(a['timestamp']).strftime('%H:%M')}: {a['alert_type']} ({a['severity']}) - {a['description']}"
                for a in alerts
            ])
            
            briefing = f"""
## Security Briefing for the Last {time_period}

**Executive Summary:**
{len(alerts)} incidents were reported. The general security level is {self.model.name}.

**Key Incidents:**
{alerts_summary}

**Recommendations:**
- Monitor the situation closely.
- Keep the community informed of significant developments.
            """
            return briefing

        return LlmAgent(
            name="SecurityCoordinatorTool",
            model=self.model,
            instruction="""You are a security coordination expert. Your role is to:
            1. Review analyzed security alerts
            2. Check for patterns with recent alerts using assess_threat_level.
            3. Coordinate appropriate responses
            4. Request approval for critical actions (like contacting authorities)
            5. Generate security briefings for leadership using generate_community_briefing.
            
            Use check_recent_alerts to identify patterns.
            Use request_approval for actions requiring human oversight.""",
            tools=[check_recent_alerts, request_approval, assess_threat_level, generate_community_briefing]
        )
    
    def _create_notification_agent(self) -> LlmAgent:
        """Agent that handles community notifications"""
        
        def broadcast_alert(alert_id: str, radius_km: float, priority: str) -> Dict:
            """
            Broadcast an alert to community members.
            
            Args:
                alert_id: ID of the alert to broadcast
                radius_km: Radius in kilometers for notification
                priority: Priority level (low, medium, high, critical)
            
            Returns:
                Broadcast status
            """
            if alert_id not in self.alerts:
                return {"status": "error", "message": "Alert not found"}
            
            alert = self.alerts[alert_id]
            
            # Simulate broadcast
            return {
                "status": "success",
                "alert_id": alert_id,
                "recipients": int(radius_km * 50),  # Simulated
                "priority": priority,
                "timestamp": datetime.utcnow().isoformat()
            }
        
        def generate_safety_tips(alert_type: str) -> List[str]:
            """
            Generate safety tips based on alert type.
            
            Args:
                alert_type: Type of security alert
            
            Returns:
                List of safety tips
            """
            tips_db = {
                "theft": [
                    "Lock all doors and windows",
                    "Keep valuables out of sight",
                    "Install security cameras",
                    "Report suspicious activity"
                ],
                "fire": [
                    "Evacuate immediately",
                    "Call 911",
                    "Do not use elevators",
                    "Meet at designated assembly point"
                ],
                "suspicious_person": [
                    "Stay alert and aware",
                    "Travel in groups when possible",
                    "Report to authorities",
                    "Do not confront directly"
                ]
            }
            
            alert_key = alert_type.lower().replace(" ", "_")
            return tips_db.get(alert_key, [
                "Stay vigilant",
                "Report any concerns to authorities",
                "Look out for your neighbors"
            ])
        
        return LlmAgent(
            name="NotificationTool",
            model=self.model,
            instruction="""You are a community notification specialist. Your role is to:
            1. Broadcast security alerts to affected community members
            2. Generate helpful safety tips
            3. Ensure clear, non-alarming communication
            4. Prioritize notifications based on severity
            
            Use broadcast_alert to notify community members.
            Use generate_safety_tips to provide actionable advice.""",
            tools=[broadcast_alert, generate_safety_tips]
        )
    
    async def process_security_report(
        self,
        raw_report: str,
        reporter_location: str,
        community_context: Dict,
        session_id: Optional[str] = None
    ) -> str:
        """
        Process a security report using the Chief of Security agent.
        """
        
        # Create or get session
        if not session_id:
            session_id = f"session_{datetime.utcnow().timestamp()}"
        
        session = await self.session_service.get_session(
            app_name=self.chief_agent.name,
            user_id="default_user",
            session_id=session_id
        )
        if session is None:
            session = await self.session_service.create_session(
                app_name=self.chief_agent.name,
                user_id="default_user",
                session_id=session_id
            )
        
        # Create a prompt for the chief agent
        prompt = f"""Please process the following security report:        
        Report: "{raw_report}"
        Location: {reporter_location}
        Community Context: {community_context.get('name', 'Unknown')}
        """
        
        # Run the chief agent
        events = []
        async for event in self.chief_agent_runner.run_async(
            user_id="default_user",
            session_id=session_id,
            new_message=types.Content(parts=[types.Part(text=prompt)])
        ):
            events.append(event)
        
        last_content = None
        for event in reversed(events):
            if event.content:
                last_content = event.content
                break
        
        if last_content:
            merged_text = '\n'.join(p.text for p in last_content.parts if p.text)
            return merged_text
        else:
            return ""

    
    async def approve_action(self, approval_id: str, approved: bool) -> Dict:
        """
        Approve or reject a pending action (resume long-running operation).
        
        Args:
            approval_id: ID of the approval request
            approved: Whether the action is approved
        
        Returns:
            Result of the approval
        """
        if approval_id not in self.pending_approvals:
            return {"status": "error", "message": "Approval request not found"}
        
        request = self.pending_approvals[approval_id]
        request["status"] = "approved" if approved else "rejected"
        request["resolved_at"] = datetime.utcnow().isoformat()
        
        if approved:
            # Execute the approved action
            alert_id = request["alert_id"]
            if alert_id in self.alerts:
                self.alerts[alert_id].status = "escalated"
        
        return {
            "status": "success",
            "approval_id": approval_id,
            "action": request["action"],
            "approved": approved
        }
    
    async def get_session_history(self, session_id: str) -> List[Dict]:
        """
        Retrieve conversation history from a session.
        
        Args:
            session_id: Session identifier
        
        Returns:
            List of messages in the session
        """
        session = await self.session_service.get_session(session_id)
        if not session:
            return []
        
        return [
            {
                "role": msg.role,
                "content": msg.content,
                "timestamp": msg.timestamp
            }
            for msg in session.messages
        ]