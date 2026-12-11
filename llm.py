import os
import time 
from dotenv import load_dotenv
from google import genai
from google.genai import types , errors

load_dotenv()
client = genai.Client()
MODEL = os.getenv("GEMINI_MODEL")

def ask_llm(question,system="You are a helpful support assistant.",retries = 3):
    for attempt in range(retries):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=question,
                config=types.GenerateContentConfig(
                    system_instruction=system,
                    max_output_tokens=500,
                ),
            )
            return response.text
        except errors.ServerError:
            wait = 2 ** attempt
            print(f"Model busy, retrying in {wait} seconds...")
            time.sleep(wait)
    return None
