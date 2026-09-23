import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain.tools import tool
from langchain.agents import create_agent

# ─────────────────────────────────────
# LOAD ENV
# ─────────────────────────────────────
load_dotenv(Path(__file__).parent / ".env")

# ─────────────────────────────────────
# INITIALIZE LLM
# ─────────────────────────────────────
from langchain_anthropic import ChatAnthropic
llm = ChatAnthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
    model="claude-haiku-4-5-20251001"
)

# ─────────────────────────────────────
# TOOL 1 — Generate Test Cases
# ─────────────────────────────────────
@tool
def generate_test_cases(user_story: str) -> str:
    """Generate detailed test cases from a user story."""
    prompt = f"""
    You are a QA Expert. Generate detailed test cases for:
    {user_story}

   Include 3 positive, 2 negative, 1 edge case.
   Format: Test ID, Title, Steps, Expected Result.
    """
    response = llm.invoke(prompt)
    return response.content

# ─────────────────────────────────────
# AGENT SETUP
# ─────────────────────────────────────
tools = [generate_test_cases]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""You are an expert QA Engineer.
    Your job is to generate detailed test cases
    from user stories using the generate_test_cases tool.
    Always use the generate_test_cases tool!"""
)

# ─────────────────────────────────────
# RUN AGENT
# ─────────────────────────────────────
print("🤖 Test Case Generator Agent Ready!")
print("-" * 50)

user_story = """
As a user, I want to login to the application
with valid username and password,
so that I can access my dashboard.
"""

print(f"📋 User Story: {user_story}")
print("-" * 50)
print("🧠 Agent thinking...\n")

result = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": f"Generate test cases for this user story: {user_story}"
        }
    ]
})

# ─────────────────────────────────────
# DISPLAY RESULT
# ─────────────────────────────────────
print("\n" + "=" * 50)
print("✅ TEST CASES GENERATED!")
print("=" * 50)

messages = result["messages"]
for message in reversed(messages):
    if hasattr(message, 'content') and message.content:
        if hasattr(message, 'type') and message.type == "ai":
            print(message.content)
            break