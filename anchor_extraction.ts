/** Extract anchors from free text via OpenRouter. */

export async function extractAnchors(text: string): Promise<string> {
  const response = await fetch("https://openrouter.ai/api/v1/chat/completions", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      model: "openai/gpt-4o",
      messages: [
        {
          role: "user",
          content: "Extract person, app, intent, and goal as JSON. " + text,
        },
      ],
    }),
  });
  const data = await response.json();
  return data.choices[0].message.content;
}
