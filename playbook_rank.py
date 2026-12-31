"""Rank playbooks for a request."""

import litellm


def rank_playbooks(query: str, options: list[str]) -> str:
    response = litellm.completion(
        model="openrouter/google/gemma-4-26b-a4b-it",
        messages=[
            {
                "role": "user",
                "content": "Rank these playbooks by how well they answer the query. " + query,
            }
        ],
    )
    return response.choices[0].message.content
