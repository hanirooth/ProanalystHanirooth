import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("DEEPINFRA_API_KEY")

API_URL = "https://api.deepinfra.com/v1/openai/chat/completions"


def ask_llm(context, question):

    system_prompt = """
You are a Senior Upwork API Consultant.

Answer ONLY from the provided documentation.

If the answer is not present in the context, respond exactly with:

I'm sorry, but the provided documentation does not contain that information.
"""

    user_prompt = f"""
Context:
{context}

Question:
{question}
"""

    response = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo",
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        }
    )

    result = response.json()

    return result["choices"][0]["message"]["content"]


if __name__ == "__main__":

    context = """
TTL for an access token is 24 hours.
TTL for a refresh token is 2 weeks.
"""

    question = "How long is an OAuth access token valid?"

    answer = ask_llm(context, question)

    print("\nANSWER:\n")
    print(answer)