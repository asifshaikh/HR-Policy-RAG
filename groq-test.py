import os
import time
import groq
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)

try:
    start_time = time.perf_counter()

    response = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            },
            {
                "role": "user",
                "content": "Explain DevOps in three sentences."
            }
        ],
        temperature=0.7,
        max_completion_tokens=500
    )

    end_time = time.perf_counter()

    print("API Key Status: SUCCESS")
    print("Model:", response.model)
    print("Response Time:", round(end_time - start_time, 2), "seconds")

    print("\nAI Response:")
    print(response.choices[0].message.content)

    print("\nToken Usage:")
    print("Input Tokens:", response.usage.prompt_tokens)
    print("Output Tokens:", response.usage.completion_tokens)
    print("Total Tokens:", response.usage.total_tokens)

except groq.AuthenticationError:
    print("ERROR: Invalid or expired API key.")

except groq.RateLimitError:
    print("ERROR: API rate limit exceeded.")

except groq.APIConnectionError:
    print("ERROR: Unable to connect to Groq API.")

except groq.APIStatusError as e:
    print("HTTP Status Code:", e.status_code)
    print("ERROR:", e.message)

except Exception as e:
    print("ERROR:", str(e))