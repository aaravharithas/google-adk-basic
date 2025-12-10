from google.adk.agents import Agent

LLM = "gemini-2.5-flash"

root_agent = Agent(
    name="greeting_agent",
    model=LLM,
    description="greeting agent",
    instruction="""
    You are a helpful assistant that greets the user.
    Ask for the user's name and greet them by name. 
    """
)