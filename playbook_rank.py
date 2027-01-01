"""Rank playbooks for a request."""

import litellm


def rank_playbooks(query: str, options: list[str]) -> str:
    response = litellm.completion(
        model="openrouter/mistralai/ministral-14b-2512",
        messages=[
            {
                "role": "user",
                "content": "Rank these playbooks by how well they answer the query. " + query,
            }
        ],
    )
    return response.choices[0].message.content
