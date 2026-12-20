"""عامل هوش مصنوعی اختیاری با اجرای امن محاسبات در برنامه محلی."""

import json
import math
import os
import socket
import urllib.error
import urllib.parse
import urllib.request

from calculator import calculate, OPERATIONS

REQUEST_TIMEOUT = 30
MAX_ERROR_BODY = 500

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
                "operation": {
                    "type": "string",
                    "enum": list(OPERATIONS),
                },
            },
            "required": ["a", "b", "operation"],
            "additionalProperties": False,
        },
    },
}]


def _validate_api_url(base_url):
    """اعتبارسنجی آدرس پایه و جلوگیری از ارسال کلید به مقصد نامعتبر."""
    if not isinstance(base_url, str) or not base_url.strip():
        raise RuntimeError("آدرس پایه API تنظیم نشده یا معتبر نیست.")

    parsed = urllib.parse.urlsplit(base_url.strip())
    local_hosts = {"localhost", "127.0.0.1", "::1"}

    if not parsed.hostname or parsed.query or parsed.fragment:
        raise RuntimeError("آدرس پایه API معتبر نیست.")

    if parsed.scheme != "https":
        if not (parsed.scheme == "http" and parsed.hostname.lower() in local_hosts):
            raise RuntimeError("برای ارسال کلید API باید از HTTPS استفاده شود.")

    if parsed.username or parsed.password:
        raise RuntimeError("نام کاربری و رمز نباید داخل آدرس API قرار بگیرند.")

    return base_url.strip().rstrip("/") + "/chat/completions"


def _post_chat_completion(url, api_key, payload):
    """درخواست HTTP را ارسال و پاسخ JSON را با مدیریت خطا برمی‌گرداند."""
    request = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + api_key,
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
            raw_body = response.read()
        try:
            data = json.loads(raw_body.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            raise RuntimeError("پاسخ سرویس، JSON معتبر نیست.")

        if not isinstance(data, dict):
            raise RuntimeError("ساختار پاسخ سرویس معتبر نیست.")
        return data

    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        detail = detail[:MAX_ERROR_BODY]
        raise RuntimeError(
            "خطای HTTP {0}: {1}".format(exc.code, detail or "بدون توضیح")
        )
    except urllib.error.URLError as exc:
        reason = getattr(exc, "reason", exc)
        if isinstance(reason, (socket.timeout, TimeoutError)):
            raise RuntimeError("مهلت انتظار برای پاسخ سرویس تمام شد.")
        raise RuntimeError("ارتباط با سرویس برقرار نشد: {0}".format(reason))
    except (socket.timeout, TimeoutError):
        raise RuntimeError("مهلت انتظار برای پاسخ سرویس تمام شد.")
    except OSError as exc:
        raise RuntimeError("خطا در ارتباط شبکه: {0}".format(exc))


def _get_assistant_message(response, stage):
    """پیام دستیار را از ساختار استاندارد پاسخ استخراج می‌کند."""
    try:
        choices = response["choices"]
        if not isinstance(choices, list) or not choices:
            raise ValueError
        message = choices[0]["message"]
        if not isinstance(message, dict):
            raise ValueError
        return message
    except (KeyError, IndexError, TypeError, ValueError):
        raise RuntimeError(
            "پاسخ {0} سرویس ساختار مورد انتظار را ندارد.".format(stage)
        )


def run_agent(a, b, operation):
    """نتیجه را محلی محاسبه می‌کند و از AI فقط برای توضیح آن کمک می‌گیرد."""
    # ابتدا ورودی و عملیات را محلی بررسی می‌کنیم؛ برای این مرحله API لازم نیست.
    try:
        local_result = calculate(a, b, operation)
    except (TypeError, ValueError, ZeroDivisionError, OverflowError) as exc:
        raise RuntimeError("ورودی یا عملیات معتبر نیست: {0}".format(exc))

    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError(
            "کلید API تنظیم نشده است. برای محاسبات عادی نیازی به API نیست."
        )

    base_url = os.environ.get(
        "OPENAI_BASE_URL", "https://api.openai.com/v1"
    ).strip()
    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini").strip()

    if not model:
        raise RuntimeError("نام مدل هوش مصنوعی تنظیم نشده است.")

    url = _validate_api_url(base_url)

    messages = [
        {
            "role": "system",
            "content": (
                "You are a clear math tutor. Call the calculate tool exactly "
                "once with the exact two input numbers and requested operation. "
                "After receiving the tool result, explain it briefly. "
                "Never invent or change the calculated result."
            ),
        },
        {
            "role": "user",
            "content": (
                "Calculate {0} and {1} using operation {2}.".format(
                    a, b, operation
                )
            ),
        },
    ]

    first = _post_chat_completion(url, api_key, {
        "model": model,
        "messages": messages,
        "tools": TOOL_DEFINITIONS,
        "tool_choice": "required",
    })

    assistant_message = _get_assistant_message(first, "اول")
    calls = assistant_message.get("tool_calls")

    if not isinstance(calls, list) or len(calls) != 1:
        raise RuntimeError("مدل باید دقیقاً یک فراخوانی ابزار ارسال کند.")

    call = calls[0]
    if not isinstance(call, dict):
        raise RuntimeError("ساختار فراخوانی ابزار معتبر نیست.")

    function = call.get("function")
    if not isinstance(function, dict):
        raise RuntimeError("اطلاعات تابع در فراخوانی ابزار معتبر نیست.")

    if function.get("name") != "calculate":
        raise RuntimeError("مدل ابزار ناشناخته‌ای درخواست کرده است.")

    call_id = call.get("id")
    if not isinstance(call_id, str) or not call_id.strip():
        raise RuntimeError("شناسه فراخوانی ابزار معتبر نیست.")

    try:
        args_text = function.get("arguments")
        if not isinstance(args_text, str):
            raise ValueError("آرگومان‌ها باید متن JSON باشند.")

        args = json.loads(args_text)
        if not isinstance(args, dict):
            raise ValueError("آرگومان‌ها باید یک شیء JSON باشند.")

        if set(args) != {"a", "b", "operation"}:
            raise ValueError("تعداد یا نام آرگومان‌ها معتبر نیست.")

        tool_a = args["a"]
        tool_b = args["b"]
        tool_operation = args["operation"]

        if isinstance(tool_a, bool) or isinstance(tool_b, bool):
            raise ValueError("مقادیر عددی نباید از نوع بولی باشند.")

        if not isinstance(tool_a, (int, float)):
            raise ValueError("عدد اول معتبر نیست.")
        if not isinstance(tool_b, (int, float)):
            raise ValueError("عدد دوم معتبر نیست.")
        if not math.isfinite(float(tool_a)) or not math.isfinite(float(tool_b)):
            raise ValueError("اعداد باید محدود و معتبر باشند.")

        if (float(tool_a), float(tool_b), tool_operation) != (
            float(a), float(b), operation
        ):
            raise ValueError("مدل ورودی یا عملیات درخواستی را تغییر داده است.")

        # نتیجه مرجع همیشه از محاسبه محلی می‌آید، نه از پاسخ مدل.
        verified_result = calculate(tool_a, tool_b, tool_operation)
        if verified_result != local_result:
            raise ValueError("نتیجه ابزار با محاسبه محلی مطابقت ندارد.")

    except RuntimeError:
        raise
    except (ValueError, KeyError, TypeError, OverflowError) as exc:
        raise RuntimeError("پارامترهای ابزار معتبر نیستند: {0}".format(exc))

    messages.append(assistant_message)
    messages.append({
        "role": "tool",
        "tool_call_id": call_id,
        "content": str(local_result),
    })

    final = _post_chat_completion(url, api_key, {
        "model": model,
        "messages": messages,
    })

    final_message = _get_assistant_message(final, "نهایی")
    answer = final_message.get("content")

    if not isinstance(answer, str) or not answer.strip():
        raise RuntimeError("سرویس پاسخ توضیحی خالی برگرداند.")

    return answer.strip()
