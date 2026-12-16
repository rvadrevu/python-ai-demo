from google import genai
import ollama
import os
from dotenv import load_dotenv
from pathlib import Path
env_path = Path(__file__).parent / "local.env"
load_dotenv(dotenv_path=env_path)

Google_API_key = os.getenv("GeminiAI_API_key")
# print(Google_API_key)
# Automatically picks up GEMINI_API_KEY from your environment
google_api_client = genai.Client(api_key=Google_API_key)

def call_gemini_llm(prompt):
    response = google_api_client.models.generate_content(
        model = "gemini-3.6-flash",
        contents=prompt
    )
    return response.text

def call_local_llm(prompt):
    response = ollama.generate(
        model = "llama3.2",
        prompt = "Generate a structuted output for the below response. The output Problem Statement, Possible Solutions and Summary \n"+prompt
    )
    return response["response"]

## Call the specific llm based on your need or conditionally

user_input = input("Enter your instruction: ")

print("User Input: ",user_input)

gemini_response = call_gemini_llm(user_input)
print("=== External LLM Model AI Response ===")
print(gemini_response)

local_api_response = call_local_llm(gemini_response)

print("=== Local LLM Model AI Response ===")
print(gemini_response)