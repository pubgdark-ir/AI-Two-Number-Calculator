
"""رابط خط فرمان؛ دریافت ورودی و نمایش نتیجه."""

from calculator import calculate, OPERATIONS
from agent import run_agent


MENU_OPERATIONS = {
    "1": "add",
    "2": "subtract",
    "3": "multiply",
    "4": "divide",
}


def read_number(prompt):
    """تا زمان دریافت عدد معتبر، ورودی را تکرار می‌کند."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("ورودی معتبر نیست؛ نمونه: 12 یا 3.5")


def show_menu():
    """گزینه‌های اصلی برنامه را نمایش می‌دهد."""
    print("\n--- منوی ماشین‌حساب ---")
    print("1) جمع")
    print("2) تفریق")
    print("3) ضرب")
    print("4) تقسیم")
    print("5) توضیح محاسبه با عامل هوش مصنوعی (اختیاری)")
    print("0) خروج")


def choose_ai_operation():
    """برای حالت AI، نوع عملیات را از کاربر می‌پرسد."""
    print("\nنوع عملیات برای عامل هوش مصنوعی:")
    for key, operation in MENU_OPERATIONS.items():
        print("{0}) {1}".format(key, OPERATIONS[operation]))

    while True:
        choice = input("انتخاب عملیات (1 تا 4): ").strip()
        if choice in MENU_OPERATIONS:
            return MENU_OPERATIONS[choice]
        print("لطفاً عددی بین 1 تا 4 وارد کنید.")


def main():
    """چرخه اصلی برنامه."""
    print("Smart Calculator - ماشین‌حساب هوشمند چهارعملیاتی")

    while True:
        show_menu()
        choice = input("انتخاب شما: ").strip()

        if choice == "0":
            print("برنامه پایان یافت.")
            break

        if choice not in MENU_OPERATIONS and choice != "5":
            print("گزینه نامعتبر است.")
            continue

        operation = (
            choose_ai_operation()
            if choice == "5"
            else MENU_OPERATIONS[choice]
        )

        first = read_number("عدد اول: ")
        second = read_number("عدد دوم: ")

        if choice == "5":
            try:
                print(
                    "پاسخ عامل هوش مصنوعی:",
                    run_agent(first, second, operation)
                )
            except RuntimeError as exc:
                print("عامل هوش مصنوعی اجرا نشد:", exc)
            continue

        try:
            result = calculate(first, second, operation)
            print(
                "نتیجه {0}: {1}".format(
                    OPERATIONS[operation],
                    result
                )
            )
        except (TypeError, ValueError, ZeroDivisionError) as exc:
            print("خطای محاسبه:", exc)


if __name__ == "__main__":
    main()
