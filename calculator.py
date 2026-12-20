"""هسته محاسباتی ماشین‌حساب؛ مستقل از ورودی ترمینال و اینترنت."""
import math

OPERATIONS = {
    "add": "جمع",
    "subtract": "تفریق",
    "multiply": "ضرب",
    "divide": "تقسیم",
}


def _validate_numbers(a, b):
    """اعتبارسنجی ورودی‌ها و جلوگیری از bool، متن و عددهای نامتناهی."""
    for value in (a, b):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("هر دو ورودی باید عدد صحیح یا اعشاری باشند.")
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError("عدد باید محدود و معتبر باشد.")


def add(a, b):
    """دو عدد را جمع می‌کند."""
    _validate_numbers(a, b)
    return a + b


def subtract(a, b):
    """عدد دوم را از عدد اول کم می‌کند."""
    _validate_numbers(a, b)
    return a - b


def multiply(a, b):
    """دو عدد را در هم ضرب می‌کند."""
    _validate_numbers(a, b)
    return a * b


def divide(a, b):
    """عدد اول را بر عدد دوم تقسیم می‌کند."""
    _validate_numbers(a, b)
    if b == 0:
        raise ZeroDivisionError("تقسیم بر صفر مجاز نیست.")
    return a / b


def calculate(a, b, operation):
    """بر اساس نام عملیات، تابع محاسباتی مناسب را اجرا می‌کند."""
    _validate_numbers(a, b)
    if not isinstance(operation, str) or operation not in OPERATIONS:
        raise ValueError(
            "عملیات نامعتبر است؛ یکی از این موارد را انتخاب کنید: "
            + ", ".join(OPERATIONS)
        )
    functions = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide,
    }
    return functions[operation](a, b)
