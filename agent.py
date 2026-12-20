"""اتصال اختیاری به API سازگار با قالب OpenAI و اجرای ابزار محلی."""
import json
import os
import urllib.error
import urllib.request

from calculator import calculate, OPERATIONS


TOOL_DEFINITIONS = [{
    "type": "function",
    "function": {
        "name": "calculate",
        "description": "اجرای دقیق یک عملیات حسابی روی دو عدد",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {"type": "number"},
                "b": {"type": "number"},
                "operation": {"type": "string", "enum": list(OPERATIONS)},
            },
            "required": ["a", "b", "operation"],
            "additionalProperties": False,
        },
    },
}]


def _post_chat_completion(url, api_key, payload):
    """یک درخواست HTTP می‌فرستد و پاسخ JSON را برمی‌گرداند."""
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
        with urllib.request.urlopen(request, timeout=45) as response:
            try:
                return json.loads(response.read().decode("utf-8"))
            except (ValueError, UnicodeDecodeError):
                raise RuntimeError("پاسخ سرویس، JSON معتبر نیست.")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError("خطای HTTP {0}: {1}".format(exc.code, detail))
    except urllib.error.URLError as exc:
        raise RuntimeError("ارتباط با سرویس برقرار نشد: {0}".format(exc.reason))
    except TimeoutError:
        raise RuntimeError("مهلت انتظار برای پاسخ سرویس تمام شد.")


def run_agent(a, b, operation):
    """درخواست توضیح می‌کند؛ نتیجه ابزار فقط با محاسبه محلی تولید می‌شود."""
    if operation not in OPERATIONS:
        raise RuntimeError("نوع عملیات نامعتبر است.")
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "کلید API تنظیم نشده است. برای محاسبات عادی نیازی به API نیست."
        )

    base_url = os.environ.get(
        "OPENAI_BASE_URL", "https://api.openai.com/v1"
    ).rstrip("/")
    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    if not base_url.startswith(("https://", "http://")):
        raise RuntimeError("آدرس پایه API معتبر نیست.")
    url = base_url + "/chat/completions"

    messages = [
        {
            "role": "system",
            "content": (
                "You are a clear math tutor. Call the calculate tool exactly "
                "once with the exact two input numbers and requested operation. "
                "Then explain the locally calculated result briefly."
            ),
        },
        {
            "role": "user",
            "content": "Calculate {0} and {1} using operation {2}.".format(
                a, b, operation
            ),
        },
    ]
    first = _post_chat_completion(url, api_key, {
        "model": model,
        "messages": messages,
        "tools": TOOL_DEFINITIONS,
        "tool_choice": "required",
    })
    try:
        assistant_message = first["choices"][0]["message"]
        calls = assistant_message["tool_calls"]
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("پاسخ اولیه سرویس ساختار مورد انتظار را ندارد.")

    if len(calls) != 1:
        raise RuntimeError("مدل باید دقیقاً یک فراخوانی ابزار ارسال کند.")

    call = calls[0]
    function = call.get("function", {})
    if function.get("name") != "calculate":
        raise RuntimeError("مدل ابزار ناشناخته‌ای درخواست کرده است.")
    try:
        args = json.loads(function.get("arguments", "{}"))
        tool_a = float(args["a"])
        tool_b = float(args["b"])
        tool_operation = args["operation"]
        if (tool_a, tool_b, tool_operation) != (float(a), float(b), operation):
            raise RuntimeError("مدل ورودی یا عملیات درخواستی را تغییر داده است.")
        result = calculate(tool_a, tool_b, tool_operation)
        call_id = call["id"]
    except RuntimeError:
        raise
    except (ValueError, KeyError, TypeError, ZeroDivisionError) as exc:
        raise RuntimeError("پارامترهای ابزار معتبر نیستند: {0}".format(exc))

    messages.append(assistant_message)
    messages.append({
        "role": "tool",
        "tool_call_id": call_id,
        "content": str(result),
    })
    final = _post_chat_completion(url, api_key, {
        "model": model,
        "messages": messages,
    })
    try:
        answer = final["choices"][0]["message"].get("content")
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("پاسخ نهایی سرویس ساختار مورد انتظار را ندارد.")
    if not isinstance(answer, str) or not answer.strip():
        raise RuntimeError("سرویس پاسخ توضیحی خالی برگرداند.")
    return answer.strip()
