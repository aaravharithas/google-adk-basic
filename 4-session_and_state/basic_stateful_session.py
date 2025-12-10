# import uuid

# from dotenv import load_dotenv
# from google.adk.runners import Runner
# from google.adk.sessions import InMemorySessionService
# # from google.adk.sessions import database_session_service # for storing the session in database
# # from google.adk.sessions import VertexAiSessionService # for storing the session on google cloud

# from google.genai import types
# from question_answering_agent import question_answering_agent

# load_dotenv()


# # Create a new session service to store state
# session_service_stateful = InMemorySessionService()

# initial_state = {
#     "user_name": "Aarav Harithas",
#     "user_preferences": """
#         I like to play Chess, online games.
#         My favorite food is None.
#         My favorite anime series are Breserk, AOT.
#     """,
# }

# # Create a NEW session
# APP_NAME = "Aarav Bot"
# USER_ID = "aaravharithas"
# SESSION_ID = str(uuid.uuid4())
# stateful_session = session_service_stateful.create_session(
#     app_name=APP_NAME,
#     user_id=USER_ID,
#     session_id=SESSION_ID,
#     state=initial_state,
# )
# print("CREATED NEW SESSION:")
# print(f"\tSession ID: {SESSION_ID}")

# runner = Runner(
#     agent=question_answering_agent,
#     # agent=agent,
#     app_name=APP_NAME,
#     session_service=session_service_stateful,
# )

# new_message = types.Content(
#     role="user", parts=[types.Part(text="What is Aarav's favorite anime series?")]
# )

# for event in runner.run(
#     user_id=USER_ID,
#     session_id=SESSION_ID,
#     new_message=new_message,
# ):
#     if event.is_final_response():
#         if event.content and event.content.parts:
#             print(f"Final Response: {event.content.parts[0].text}")

# print("==== Session Event Exploration ====")
# session = session_service_stateful.get_session(
#     app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
# )

# # Log final Session state
# print("=== Final Session State ===")
# for key, value in session.state.items():
#     print(f"{key}: {value}")





import uuid
import asyncio

from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from question_answering_agent import question_answering_agent

load_dotenv()

session_service_stateful = InMemorySessionService()

initial_state = {
    "user_name": "Aarav Harithas",
    "user_preferences": """
        I like to play Chess, online games.
        My favorite food is None.
        My favorite anime series are Berserk, AOT.
    """,
}

APP_NAME = "Aarav Bot"
USER_ID = "aaravharithas"
SESSION_ID = str(uuid.uuid4())
async def main():
    # Create session (async)
    await session_service_stateful.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
        state=initial_state,
    )

    print("CREATED NEW SESSION:")
    print(f"\tSession ID: {SESSION_ID}")

    runner = Runner(
        agent=question_answering_agent,
        app_name=APP_NAME,
        session_service=session_service_stateful,
    )

    new_message = types.Content(
        role="user",
        parts=[types.Part(text="What thing Aarav like?")]
    )

    # --- FIX: use run_async ---
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=new_message,
    ):
        if event.is_final_response():
            print("Final Response:", event.content.parts[0].text)

    # Fetch session afterwards (async)
    session = await session_service_stateful.get_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )

    print("=== Final Session State ===")
    for k, v in session.state.items():
        print(k, ":", v)


asyncio.run(main())
