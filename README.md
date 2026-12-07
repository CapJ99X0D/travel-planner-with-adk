# Travel Planner with Google ADK

An AI travel-planning assistant built with the Google Agent Development Kit (ADK). This repository contains the agent modules and Python project configuration.

## Project structure

- `travel_planner/` — agent and helper modules
- `pyproject.toml` and `uv.lock` — Python dependencies

## Setup

1. Install Python and `uv`.
2. Clone this repository.
3. Copy `.env.example` to `.env` and add your own Google AI credentials. Never commit `.env` or API keys.
4. Install dependencies with `uv sync`.
5. Run the agent with the Google ADK command for this project.

Local ADK session databases and virtual environments should remain untracked.
