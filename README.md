# AI Two-Number Calculator

A small command-line project that demonstrates an AI agent using a calculator tool to add two numbers.

## Important
- The agent needs an API key for an OpenAI-compatible Chat Completions API.
- Never commit API keys to GitHub.
- This project is a learning starter. Complete and verify each stage on your own computer, then update the documentation with what actually happened.

## Requirements
- Python 3.8+
- Internet access for the AI-agent mode
- An API key and a compatible API endpoint/model

## Run
1. Open Command Prompt in this folder.
2. Set your API key for the current CMD window:

   `set OPENAI_API_KEY=your_api_key_here`

3. (Optional) Set the API endpoint and model if your provider requires it:

   `set OPENAI_BASE_URL=https://api.openai.com/v1`

   `set OPENAI_MODEL=gpt-4o-mini`

4. Run:

   `python main.py`

If no API key is configured, the program explains how to configure it; it does not pretend that an AI agent ran.

## Git workflow
After verifying a stage, use:
- `git status`
- `git add .`
- `git commit -m "Describe the completed stage"`

Push to GitHub only after creating your own empty repository and configuring its remote.
# ماشین حساب دو عدد با کمک هوش مصنوعی

## معرفی پروژه
این پروژه یک برنامه ساده با زبان پایتون است که دو عدد را دریافت کرده و حاصل جمع آن‌ها را محاسبه می‌کند.

همچنین امکان استفاده از یک عامل هوش مصنوعی (AI Agent) برای انجام محاسبه از طریق ابزار فراخوانی (Tool Calling) در پروژه در نظر گرفته شده است.

## امکانات پروژه
- دریافت دو عدد از کاربر
- محاسبه جمع دو عدد
- اجرای محاسبه به‌صورت محلی
- امکان استفاده از عامل هوش مصنوعی
- استفاده از تست‌های خودکار
- مستندات مراحل توسعه پروژه

## ساختار فایل‌ها
- main.py: فایل اصلی اجرای برنامه
- calculator.py: تابع محاسبه جمع
- agent.py: کد اتصال عامل هوش مصنوعی
- tests/: پوشه تست‌های برنامه
- docs/: مستندات مراحل پروژه
- README.md: معرفی پروژه

## پیش‌نیازها
- نصب Python نسخه 3.8 یا بالاتر

## روش اجرا
در محیط خط فرمان وارد پوشه پروژه شوید و دستور زیر را اجرا کنید:

python main.py

سپس دو عدد وارد کرده و گزینه محاسبه محلی را انتخاب کنید.

## اجرای تست‌ها
برای اجرای تست‌های خودکار از دستور زیر استفاده کنید:

python -m unittest discover -s tests

## وضعیت پروژه
بخش ماشین حساب محلی پیاده‌سازی و با موفقیت آزمایش شده است.

بخش عامل هوش مصنوعی نیز پیاده‌سازی شده است، اما اجرای آن به کلید API معتبر و اتصال اینترنت نیاز دارد.

## توسعه‌دهنده
این پروژه با زبان Python و با هدف آموزش مراحل توسعه، تست و مستندسازی نرم‌افزار تهیه شده است.
