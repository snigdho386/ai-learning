import os
from openai import OpenAI

client = OpenAI()
MODEL = os.environ["MODEL"]
PROMPT = "Suggest a short, catchy name for a motor drive monitoring dashboard."

for temp in [0, 1]:
    print(f"\n=== temperature={temp} ===")
    for i in range(3):
        resp = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": PROMPT}],
            temperature=temp,
        )
        print(f"{i+1}. {resp.choices[0].message.content.strip()}")