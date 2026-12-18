# Stage 3 — Agent integration

## Goal
Let an AI model decide to call a local calculator tool.

## Design
- `agent.py` sends the two numbers and a tool definition to a Chat Completions API.
- The model is expected to request `add_numbers`.
- Python executes the tool locally using `calculator.add`.
- The program reports failure if the model does not call the tool.

## Configuration
Set `OPENAI_API_KEY` in the command prompt. Do not write the key in source files or commit it to GitHub.
Optional variables: `OPENAI_BASE_URL`, `OPENAI_MODEL`.

## Record actual work here
Provider/model used:
Date:
Was a tool call received?:
Problems encountered:
How they were solved:
Evidence (screenshots/video):
