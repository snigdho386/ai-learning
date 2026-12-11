import os
from openai import OpenAI

client = OpenAI()
MODEL = os.environ["MODEL"]
QUESTION = "My drive shows an overcurrent fault during acceleration. What should I check first?"

def ask(messages):
    resp = client.chat.completions.create(model=MODEL, messages=messages, temperature=0)
    return resp.choices[0].message.content.strip()

print("=== WITHOUT system message ===")
print(ask([{"role": "user", "content": QUESTION}]))

print("\n=== WITH system message ===")
print(ask([
    {"role": "system", "content": (
        "You are a Lenze drive expert. "
        "Answer in max 3 bullet points. "
        "Be practical and safety-aware."
    )},
    {"role": "user", "content": QUESTION},
]))