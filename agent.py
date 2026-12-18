"""Minimal tool-using agent using the Chat Completions API.

The model is asked to call the add_numbers tool. The actual arithmetic is
performed locally by calculator.add(), not by trusting a model-generated sum.
"""
import json
import os
import urllib.error
import urllib.request

from calculator import add


def run_agent(a, b):
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is not set. In CMD run: "
            "set OPENAI_API_KEY=your_api_key_here"
        )

    base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    url = base_url + "/chat/completions"

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a simple calculator agent. You must call the "
                    "add_numbers tool to calculate the sum. Then explain the result."
                ),
            },
            {
                "role": "user",
                "content": "Add the two numbers: {0} and {1}.".format(a, b),
            },
        ],
        "tools": [
            {
                "type": "function",
                "function": {
                    "name": "add_numbers",
                    "description": "Add two numbers using the local calculator tool.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "a": {"type": "number"},
                            "b": {"type": "number"},
                        },
                        "required": ["a", "b"],
                    },
                },
            }
        ],
        "tool_choice": "auto",
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + api_key,
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError("API HTTP error {0}: {1}".format(exc.code, detail))
    except urllib.error.URLError as exc:
        raise RuntimeError("Could not connect to API: {0}".format(exc))

    try:
        message = result["choices"][0]["message"]
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("Unexpected API response: " + json.dumps(result))

    tool_calls = message.get("tool_calls") or []
    for call in tool_calls:
        function = call.get("function", {})
        if function.get("name") == "add_numbers":
            try:
                arguments = json.loads(function.get("arguments", "{}"))
                total = add(float(arguments["a"]), float(arguments["b"]))
            except (ValueError, KeyError, TypeError):
                raise RuntimeError("The agent supplied invalid tool arguments.")
            return "The agent called the local calculator tool. Result: {0}".format(total)

    # Some models may answer without calling a tool; do not claim tool use.
    raise RuntimeError(
        "The model did not call the add_numbers tool. Try again or choose direct calculator mode."
    )
