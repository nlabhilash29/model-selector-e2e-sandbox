"""Rank playbooks for a request."""

import litellm


def rank_playbooks(query: str, options: list[str]) -> str:
    response = litellm.completion(
        model="openrouter/deepseek/deepseek-v4-flash",
        messages=[
            {
                "role": "user",
                "content": "Rank these playbooks by how well they answer the query. " + query,
            }
        ],
    )
    return response.choices[0].message.content
