"""Acme gateway: classify a chat request. Currently pinned to a frontier model."""

from openai import OpenAI

client = OpenAI()


def classify_request(text: str) -> str:
    response = client.chat.completions.create(
        model="anthropic/claude-sonnet-4",
        messages=[
            {
                "role": "user",
                "content": "Pick one: Service Request, Incident, Problem, or Change. " + text,
            }
        ],
        temperature=0,
    )
    return response.choices[0].message.content
