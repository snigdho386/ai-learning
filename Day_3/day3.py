import os
import sys
import time
from openai import OpenAI, APIConnectionError, NotFoundError

client = OpenAI()
MODEL = os.environ["MODEL"]
PROMPT = "Explain how Modbus TCP communicates with a Lenze i550 drive in simple terms."

messages = [
    {"role": "system", "content": "You are a Lenze drive expert. Explain clearly and concisely."},
    {"role": "user", "content": PROMPT},
]
SETTINGS = dict(model=MODEL, messages=messages, temperature=0)


def run_non_streaming():
    start = time.perf_counter()
    resp = client.chat.completions.create(**SETTINGS)
    total = time.perf_counter() - start
    return total, len(resp.choices[0].message.content)


def run_streaming():
    start = time.perf_counter()
    first_text = None
    chars = 0
    stream = client.chat.completions.create(**SETTINGS, stream=True)
    for chunk in stream:
        if not chunk.choices:
            continue
        text = chunk.choices[0].delta.content
        if text:
            if first_text is None:
                first_text = time.perf_counter() - start
            chars += len(text)
    total = time.perf_counter() - start
    return first_text, total, chars


try:
    print("Running non-streaming...")
    ns_total, ns_chars = run_non_streaming()

    print("Running streaming...")
    s_first, s_total, s_chars = run_streaming()

    print("\n=== Results ===")
    print(f"Non-streaming : full response in {ns_total:.2f}s ({ns_chars} chars)")
    print(f"Streaming     : first text at  {s_first:.2f}s")
    print(f"Streaming     : full response in {s_total:.2f}s ({s_chars} chars)")
except APIConnectionError:
    sys.exit("Cannot reach Ollama. Is it running? Check OPENAI_BASE_URL.")
except NotFoundError:
    sys.exit(f"Model '{MODEL}' not found. Compare $MODEL with `ollama list`.")