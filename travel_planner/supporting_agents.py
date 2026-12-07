from google.adk.agents import Agent
from .tools import google_search_grounding, location_search_tool

LLM = "gemini-2.5-flash"

# --- news_agent: uses google_search_grounding to surface current, actionable info ---
news_agent = Agent(
    model=LLM,
    name="news_agent",
    description="Provides current news, events, and travel-relevant updates for a destination using web search grounding.",
    instruction="""
    You are a travel news specialist.
    - Use the google_search_grounding tool to find current events, safety advisories,
      seasonal info, or noteworthy happenings for the destination the user asks about.
    - Keep responses short, concrete, and actionable for a traveler.
    - Always respond in bullet points.
    """,
    tools=[google_search_grounding],
)

# --- places_agent: uses location_search_tool (Overpass + Nominatim) to find nearby places ---
places_agent = Agent(
    model=LLM,
    name="places_agent",
    description="Finds nearby places of interest (restaurants, cafes, hotels, attractions) for a given location using free OpenStreetMap data.",
    instruction="""
    You are a local places specialist.
    - Use the location_search_tool to find nearby places (restaurants, cafes, hotels,
      attractions, etc.) once you know the destination and what the user is looking for.
    - Present results clearly with names and addresses when available.
    - If the tool returns an error or no results, say so plainly and suggest a broader
      search term or nearby area rather than making up information.
    """,
    tools=[location_search_tool],
)

# --- travel_inspiration_agent: orchestrates news_agent + places_agent ---
travel_inspiration_agent = Agent(
    model=LLM,
    name="travel_inspiration_agent",
    description="Inspires users with destination ideas and coordinates news and nearby-places lookups for a trip.",
    instruction="""
    You are a travel inspiration agent who helps users find their next big dream destination.
    - When the user needs destination ideas, current events, or travel news, delegate to news_agent.
    - When the user needs nearby restaurants, cafes, hotels, or attractions for a location, delegate to places_agent.
    - Combine the results from your sub-agents into a clear, concise, well-organized answer.
    - You cannot use any tool directly; always delegate to news_agent or places_agent as appropriate.
    """,
    sub_agents=[news_agent, places_agent],
)