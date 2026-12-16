import os
from dotenv import load_dotenv
from pathlib import Path
from google import genai

env_path = Path(__file__).parent / "local.env"
load_dotenv(dotenv_path=env_path)
Google_API_key = os.getenv("GeminiAI_API_key")

# Automatically picks up GEMINI_API_KEY from your environment
client = genai.Client(api_key=Google_API_key)


def call_googlellm(prompt):
    response = client.models.generate_content(
        model = "gemini-3.6-flash",
        contents=prompt
    )
    return response.text

# Take User Input
user_input = input("Enter your instruction: ")
print("User Input: ",user_input)

# Call LLM API and print the response
response = call_googlellm(user_input)
print("=== AI Response ===")
print(response)
