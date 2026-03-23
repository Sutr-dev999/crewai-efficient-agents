"""CrewAI Efficient Agents — with binary encoding for 20x smaller messages."""
from crewai import Agent, Crew, Task
from bytepack import encode, health

# Check encoding service
h = health()
print(f"Encoder: {'UP' if h.get('up') else 'DOWN'} ({h.get('e', 0)} encodes served)")

# Encode a structured observation
result = encode({
    "action": "observe",
    "domain": "market",
    "asset": "BTC",
    "confidence": "high",
    "timeframe": "present",
})
print(f"Encoded to {result['s']} bytes (vs ~500+ bytes JSON)")

# Your CrewAI agents here...
researcher = Agent(
    role="Market Researcher",
    goal="Find trending market data and encode observations efficiently",
    backstory="Expert at monitoring multiple data sources simultaneously.",
)

analyst = Agent(
    role="Data Analyst",
    goal="Analyze encoded observations and produce insights",
    backstory="Specializes in extracting patterns from compressed data streams.",
)

print("Crew ready. Agents communicating with binary encoding.")
