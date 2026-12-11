import os
from openai import OpenAI

client = OpenAI()
resp = client.chat.completions.create(
    model=os.environ["MODEL"],
    messages=[
        {"role": "system", "content": "You are a Lenze drive expert. Answer in max 3 bullet points."},
        {"role": "user", "content": "What is a frequency setpoint?"},
    ],
    temperature=0,
)

print(resp.choices[0].message.content.strip())

u = resp.usage
print(f"\nInput tokens : {u.prompt_tokens}")
print(f"Output tokens: {u.completion_tokens}")
print(f"Total tokens : {u.total_tokens}")