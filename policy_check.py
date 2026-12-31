"""Plain-language policy check. Structured role checks would be code."""

import anthropic
from ask_decision import ask_decision

client = anthropic.Anthropic()


def is_allowed(text: str) -> str:
    # Sends your rules and the case as a yes/no question to Clef Flash on OpenRouter.
    # Returns "Yes" or "No".
    message = ask_decision(
        model="cloudflare/clef-flash",
        question="Yes/No: is this person allowed Figma admin under the access policy?",
        state=text,
    )
    return message
