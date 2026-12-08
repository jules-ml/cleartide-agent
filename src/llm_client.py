"""Optional HTTP client for the intent adapter. The demo does not construct it."""

import json
import os
import urllib.request


class OpenAiCompatibleClient:
    """One chat completion. Used only when the classifier switch and a key are set."""

    def complete(self, prompt: str) -> str:
        api_key = os.environ.get("CLEARTIDE_CLASSIFIER_API_KEY", "")
        model = os.environ.get("CLEARTIDE_CLASSIFIER_MODEL", "gpt-4o-mini")
        url = os.environ.get(
            "CLEARTIDE_CLASSIFIER_URL",
            "https://api.openai.com/v1/chat/completions",
        )
        body = json.dumps(
            {
                "model": model,
                "temperature": 0,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
            }
        ).encode("utf-8")
        request = urllib.request.Request(
            url,
            data=body,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = json.loads(response.read().decode("utf-8"))
        return payload["choices"][0]["message"]["content"]
