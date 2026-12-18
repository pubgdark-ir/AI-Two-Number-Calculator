# AI Agent Integration

## Overview
An AI agent was added to the two-number calculator project.

## Agent Function
The agent can understand a user's request and use the addition tool to calculate the sum of two numbers.

## Tool Calling
A tool named add_numbers is defined in agent.py.

The tool receives two numbers and returns their sum using the calculator module.

## API Configuration
The agent uses an API endpoint compatible with the OpenAI Chat Completions format.

The API key is read from the OPENAI_API_KEY environment variable.

## Important Note
The AI agent requires a valid API key and an internet connection to run.

The basic calculator works locally without an API key.
