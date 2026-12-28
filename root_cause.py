"""Diagnose a failure from mixed signals."""

from openai import OpenAI

client = OpenAI()


def diagnose(signals: str) -> str:
    response = client.chat.completions.create(
        model="openai/gpt-4o",
        messages=[
            {
                "role": "user",
                "content": "Diagnose the root cause from these mixed signals. " + signals,
            }
        ],
    )
    return response.choices[0].message.content
