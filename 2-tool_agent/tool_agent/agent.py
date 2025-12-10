
from google.adk.agents import Agent

from google.adk.tools.google_search_tool import google_search

from google.adk.tools.function_tool import FunctionTool

# ============================= for custom model: other than the gemini ==============

# from google.adk.models.lite_llm import LiteLlm
# import os
# model = LiteLlm(
#     model="openrouter/openai/gpt-4.1",
#     api_key=os.getenv("OPENROUTER_API_KEY"),
# )
# root_agent = Agent(
#     name="folder-name",
#     model=model,
#     description="detailed discription about agent",
#     instruction="""
#     detailed instruction that this agent need to follow to give desired output.
#     """
# )
# ================================= custom model ends here ============================

from datetime import datetime
def get_current_time() -> dict:
    """
    Get current time in the format of YYYY-MM-DD HH:MM:SS
    """
    return {
        "current_time":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


LLM = "gemini-2.5-flash"

root_agent = Agent(
    name="tool_agent",
    model=LLM,
    description="tool agent",
    instruction="""
    You are a helpful assistant that can use the following tools:
    - get_current_time
    """,
    # tools=[google_search]
    tools=[get_current_time]
    # tools=[get_current_time] # cannot pass multiple tools at the same time
)