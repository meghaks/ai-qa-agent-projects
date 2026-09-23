from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Initialize Groq client - no hardcoded key!
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Conversation history (memory for later!)
conversation_history = [
    {
        "role": "system",
        "content": """You are an expert QA Engineer 
        specializing in Playwright automation testing.
        Generate detailed test cases for both UI and API
        testing based on user stories provided.
        Include positive, negative and edge cases.
        Use Python with pytest framework."""
    }
]

def generate_test_cases(user_story):
    # Add user message to history
    conversation_history.append({
        "role": "user",
        "content": f"Generate Playwright UI and API test cases for: {user_story}"
    })
    
    # Call Groq API
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=conversation_history
    )
    
    # Get AI response
    ai_response = response.choices[0].message.content
    
    # Add AI response to history
    conversation_history.append({
        "role": "assistant",
        "content": ai_response
    })
    
    return ai_response

# Test it!
user_story = """
As a user, I want to login to the application
with valid username and password,
so that I can access my dashboard.
"""

print("🤖 Generating test cases...\n")
result = generate_test_cases(user_story)

print(result)
