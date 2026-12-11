import os
from openai import OpenAI

client = OpenAI()
response = client.chat.completions.create(
    model=os.environ["MODEL"],
    messages=[
        {
            "role": "user",
            "content": "In one sentence, what does a variable-frequency drive do?",
        }
    ],
)
print(response.choices[0].message.content)