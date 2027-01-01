"""Acme gateway: classify a chat request. Currently pinned to a frontier model."""

from openai import OpenAI
from ask_decision import ask_decision

client = OpenAI()


def classify_request(text: str) -> str:
    # Sends your rules and the case as a pick-one question to Liquid D1.3 on OpenRouter.
    response = ask_decision(
        model="liquid/d1.3",
        question="Pick one: Service Request, Incident, Problem, or Change.",
        state=text,
        options=["Service Request", "Incident", "Problem", "Change"],
    )
    return response
