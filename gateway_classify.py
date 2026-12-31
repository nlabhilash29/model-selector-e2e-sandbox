"""Acme gateway: classify a chat request. Currently pinned to a frontier model."""

import os

from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ.get("OPENROUTER_API_KEY", ""),
)


def classify_request(text: str) -> str:
    response = client.chat.completions.create(
        model="mistralai/ministral-3b-2512",
        messages=[
            {
                "role": "user",
                "content": "Pick one: Service Request, Incident, Problem, or Change. " + text,
            }
        ],
        temperature=0,
    )
    return response.choices[0].message.content
