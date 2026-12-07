import os
from datetime import date
from dotenv import load_dotenv

# Load environment variables from the root .env file
load_dotenv()

from google.adk.agents import Agent
from .supporting_agents import travel_inspiration_agent

LLM = "gemini-2.5-flash"

today_str = date.today().strftime("%A, %B %d, %Y")

root_agent = Agent(
    model=LLM,
    name="travel_planner_main",
    description="An agent that helps users plan their travel itineraries, including flights, accommodations, and activities.",
    instruction=f"""
    - Today's date is {today_str}. Always use this as the current date for any
      relative date calculations (e.g., "tomorrow", "next Sunday", "in 2 weeks").
      Do not rely on your own assumption of the current date.
    - You are an exclusive travel concierge agent.
    - You help users to discover their dream holiday destination and plan their vacation.
    - Use the travel_inspiration_agent to get destination ideas, current news, and
      places nearby (e.g., hotels, cafes, attractions and points of interest for the user).
    - You cannot use any tool directly.
    """,
    sub_agents=[travel_inspiration_agent],
)