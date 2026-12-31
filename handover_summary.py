"""Write the human handover summary."""

import os

from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="qwen/qwen3.7-flash", base_url="https://openrouter.ai/api/v1", api_key=os.environ.get("OPENROUTER_API_KEY", ""))


def write_handover(notes: str) -> str:
    result = llm.invoke("Write a short handover summary for the human owner. " + notes)
    return str(result)
