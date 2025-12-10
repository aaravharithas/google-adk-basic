from google.adk.agents import Agent
from dotenv import load_dotenv
load_dotenv()

LLM = "gemini-2.5-flash"

# Create the root agent
question_answering_agent = Agent(
    name="question_answering_agent",
    model=LLM,
    description="Question answering agent",
    instruction="""
    You are a helpful assistant that answers questions about the user's preferences.

    Here is some information about the user:
    Name: 
    {user_name}
    Preferences: 
    {user_preferences}
    """,
)