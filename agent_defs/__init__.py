from agents import Agent
from services.tools import check_policy, analyze_tone, suggest_response

agent = Agent(
    name="EscalationCoach",
    instructions="You are an escalation coach for customer service agents. Help them write calm, empathetic, policy-aligned replies. Never approve refunds beyond 30 days unless explicitly allowed. Flag risky wording and suggest improved drafts.",
    model="gpt-4o",
    tools=[check_policy, analyze_tone, suggest_response],
)
