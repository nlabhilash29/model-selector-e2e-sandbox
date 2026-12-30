"""Diagnose a failure from mixed signals."""

import os
from openai import OpenAI

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])


def diagnose(signals: str) -> str:
    response = client.chat.completions.create(
        model="anthropic/claude-sonnet-5.5",
        messages=[
            {
                "role": "user",
                "content": "Diagnose the root cause from these mixed signals. " + signals,
            }
        ],
    )
    return response.choices[0].message.content
