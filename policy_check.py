"""Plain-language policy check. Structured role checks would be code."""

import os

import anthropic

client = anthropic.Anthropic(
    base_url="https://openrouter.ai/api",
    api_key="",
    default_headers={"Authorization": "Bearer " + os.environ.get("OPENROUTER_API_KEY", "")},
)


def is_allowed(text: str) -> str:
    message = client.messages.create(
        model="meta-llama/llama-3.1-8b-instruct",
        max_tokens=64,
        messages=[
            {
                "role": "user",
                "content": "Yes/No: is this person allowed Figma admin under the access policy? " + text,
            }
        ],
    )
    return message.content[0].text
