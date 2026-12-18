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
