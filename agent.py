
"""AI calculator agent with a complete tool-calling cycle."""

import json
import os
import urllib.error
import urllib.request

from calculator import add


def run_agent(a, b):
    api_key = os.environ.get("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set.")

    base_url = os.environ.get(
        "OPENAI_BASE_URL",
        "https://api.openai.com/v1"
    ).rstrip("/")

    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    url = base_url + "/chat/completions"

    messages = [
        {
            "role": "system",
            "content": (
                "You are a calculator agent. "
                "Always use the add_numbers tool to calculate the sum. "
                "After receiving the tool result, explain it."
            )
        },
        {
            "role": "user",
            "content": "Add {0} and {1}.".format(a, b)
        }
    ]

    tools = [
        {
            "type": "function",
            "function": {
                "name": "add_numbers",
                "description": "Add two numbers using the local calculator.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "a": {"type": "number"},
                        "b": {"type": "number"}
                    },
                    "required": ["a", "b"]
                }
            }
        }
    ]

    def send_request():
        payload = {
            "model": model,
            "messages": messages,
            "tools": tools,
            "tool_choice": "auto"
        }

        request = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": "Bearer " + api_key
            },
            method="POST"
        )

        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.loads(response.read().decode("utf-8"))

        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(
                "API HTTP error {0}: {1}".format(exc.code, detail)
            )

        except urllib.error.URLError as exc:
            raise RuntimeError("Could not connect to API: {0}".format(exc))

    result = send_request()

    try:
        message = result["choices"][0]["message"]
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("Unexpected API response.")

    tool_calls = message.get("tool_calls") or []

    if not tool_calls:
        raise RuntimeError("The model did not call the add_numbers tool.")

    messages.append(message)

    for call in tool_calls:
        function = call.get("function", {})

        if function.get("name") != "add_numbers":
            raise RuntimeError("Unknown tool requested.")

        try:
            arguments = json.loads(function.get("arguments", "{}"))
            total = add(
                float(arguments["a"]),
                float(arguments["b"])
            )
        except (ValueError, KeyError, TypeError):
            raise RuntimeError("Invalid tool arguments.")

        messages.append({
            "role": "tool",
            "tool_call_id": call["id"],
            "content": str(total)
        })

    final_result = send_request()

    try:
        final_message = final_result["choices"][0]["message"]
        answer = final_message.get("content")
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("Unexpected final API response.")

    if not answer:
        raise RuntimeError("The model returned an empty final response.")

    return answer
