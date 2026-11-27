# Week 03 — Gen-AI Tools for the Modern Developer

## Assignment

Build a Python script that calls the OpenAI Chat Completions API and reports how many tokens the call used and what it cost.

The API key must be read from a `.env` file. It must not be written in the code or pushed to the repository.

## What the program does

`main.py` fills a prompt template, sends it to `gpt-6-luna` with a system instruction, streams the answer, then prints the token counts and estimated cost.

```text
Model: gpt-6-luna
Prompt: Explain what a token is to a new developer in under 60 words.

A token is a small unit of text...

--- Token & Cost Analysis ---
Input tokens:  45
Output tokens: 80
Total tokens:  125
Estimated cost: $0.000365
(prices: $1.0/1M input, $4.0/1M output)
```

## Requirements

| Requirement                   | How this project meets it                                              |
| ----------------------------- | ---------------------------------------------------------------------- |
| Call the Chat Completions API | `client.chat.completions.create` with model `gpt-6-luna`               |
| System instruction            | `SYSTEM_INSTRUCTION` sets the assistant's role                         |
| Prompt template               | `PROMPT_TEMPLATE` with `{topic}` and `{audience}` filled by `.format`  |
| Streaming                     | `stream=True` prints the answer as it arrives                          |
| Token & cost analysis         | Reads usage from the API and multiplies by prices from `.env`          |
| Key kept out of the repo      | `OPENAI_API_KEY` lives in `.env`, which `.gitignore` excludes          |

## About the prices

`INPUT_PRICE_PER_1M` and `OUTPUT_PRICE_PER_1M` in `.env` are placeholders (USD per 1M tokens). The token counts come from the API. The dollar cost is only an estimate until you put in the real prices.

## How to run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

`.env` should look like this (already set up in this folder):

```bash
OPENAI_API_KEY=your-key-here
OPENAI_MODEL=gpt-6-luna
INPUT_PRICE_PER_1M=1.00
OUTPUT_PRICE_PER_1M=4.00
```

Never commit `.env`. If a key is pushed to a public repository it can be blocked for everyone who shares it.
