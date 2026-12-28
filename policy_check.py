"""Plain-language policy check. Structured role checks would be code."""

import anthropic

client = anthropic.Anthropic()


def is_allowed(text: str) -> str:
    message = client.messages.create(
        model="anthropic/claude-sonnet-4",
        max_tokens=64,
        messages=[
            {
                "role": "user",
                "content": "Yes/No: is this person allowed Figma admin under the access policy? " + text,
            }
        ],
    )
    return message.content[0].text
