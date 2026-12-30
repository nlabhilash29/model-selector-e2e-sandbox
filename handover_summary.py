"""Write the human handover summary."""

from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="openai/gpt-5.6-luna")


def write_handover(notes: str) -> str:
    result = llm.invoke("Write a short handover summary for the human owner. " + notes)
    return str(result)
