"""Diagnose a failure from mixed signals."""

import os

from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ.get("OPENROUTER_API_KEY", ""),
)


def diagnose(signals: str) -> str:
    response = client.chat.completions.create(
        model="openai/gpt-5.6-luna",
        messages=[
            {
                "role": "user",
                "content": "Diagnose the root cause from these mixed signals. " + signals,
            }
        ],
    )
    return response.choices[0].message.content
