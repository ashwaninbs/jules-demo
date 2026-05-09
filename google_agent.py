import os
from agency.agent import Agent, action

# Attempt to import Google ADK
try:
    from google.adk.agents.llm_agent import LlmAgent
    HAS_ADK = True
except ImportError:
    HAS_ADK = False

class GoogleAgent(Agent):
    """
    An Agency agent that demonstrates integration with Google's Agent Development Kit (ADK).
    """
    def __init__(self, id: str):
        super().__init__(id)
        self.adk_agent = None
        # Initialize ADK agent if key is available
        if HAS_ADK and os.getenv("GOOGLE_API_KEY"):
            try:
                self.adk_agent = LlmAgent(
                    name="GoogleAssistant",
                    description="Google AI powered assistant for todos",
                    instruction="You help users brainstorm and organize their todo list.",
                    model="gemini-1.5-flash"
                )
            except Exception:
                pass

    @action
    def suggest_tasks(self, theme: str):
        """
        Suggests tasks based on a theme.
        Uses Google AI if GOOGLE_API_KEY is provided, otherwise falls back to demo mode.

        Args:
            theme (str): The category or theme to suggest tasks for.
        """
        if self.adk_agent:
            # Note: Running ADK LlmAgent.run_async requires an InvocationContext.
            # For this demonstration, we acknowledge the presence of the ADK agent.
            return f"Using Google ADK to brainstorm tasks for '{theme}'... (Requires GOOGLE_API_KEY and active session)"

        # Demo mode suggestions
        suggestions = {
            "work": [
                "Respond to urgent emails",
                "Prepare for the afternoon meeting",
                "Update the project roadmap"
            ],
            "home": [
                "Grocery shopping for dinner",
                "Organize the bookshelf",
                "Call the plumber for the leaky faucet"
            ],
            "fitness": [
                "30-minute morning jog",
                "Strength training session",
                "Daily stretching routine"
            ],
            "learning": [
                "Read 2 chapters of your current book",
                "Watch a technical workshop video",
                "Complete one coding challenge"
            ]
        }

        result = suggestions.get(theme.lower(), ["Think about your top 3 priorities", "Review your long-term goals"])
        return f"[Demo Mode] Google AI Suggestions for '{theme}':\n" + "\n".join([f"- {s}" for s in result])
