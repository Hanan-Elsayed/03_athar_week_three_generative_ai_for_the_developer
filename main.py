import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# System instruction: tells the model how to behave
SYSTEM_INSTRUCTION = "You are a helpful tutor. Keep answers short and clear."

# Prompt template: fill in topic and audience
PROMPT_TEMPLATE = "Explain {topic} to {audience} in under 60 words."


def main():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise SystemExit("Missing OPENAI_API_KEY. Add it to the .env file.")

    model = os.getenv("OPENAI_MODEL", "gpt-6-luna")
    input_price = float(os.getenv("INPUT_PRICE_PER_1M", "1.00"))
    output_price = float(os.getenv("OUTPUT_PRICE_PER_1M", "4.00"))

    # Fill the prompt template
    prompt = PROMPT_TEMPLATE.format(topic="what a token is", audience="a new developer")
    print(f"Model: {model}")
    print(f"Prompt: {prompt}\n")

    client = OpenAI(api_key=api_key)

    # Stream the response and collect token usage
    stream = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_INSTRUCTION},
            {"role": "user", "content": prompt},
        ],
        stream=True,
        stream_options={"include_usage": True},
    )

    usage = None
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
        if chunk.usage:
            usage = chunk.usage
    print("\n")

    if not usage:
        raise SystemExit("The API did not return token usage.")

    # Token and cost analysis
    prompt_tokens = usage.prompt_tokens
    completion_tokens = usage.completion_tokens
    total_tokens = usage.total_tokens
    cost = (
        prompt_tokens / 1_000_000 * input_price
        + completion_tokens / 1_000_000 * output_price
    )

    print("--- Token & Cost Analysis ---")
    print(f"Input tokens:  {prompt_tokens}")
    print(f"Output tokens: {completion_tokens}")
    print(f"Total tokens:  {total_tokens}")
    print(f"Estimated cost: ${cost:.6f}")
    print(f"(prices: ${input_price}/1M input, ${output_price}/1M output)")


if __name__ == "__main__":
    main()
