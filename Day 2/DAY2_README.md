# Day 2: Temperature, System Message, Token Usage

**Week 1: First LLM calls** · 30 min (25 build + 5 notes)

---

## Instructions for the AI assistant

Read this whole file before you begin. Then:

- Guide me **one step at a time** and wait until I say "done", "passed", or "next".
- Keep replies **short and precise**, using simple language and small examples.
- Give exact code, file names, and PowerShell commands.
- **Don't guess or invent APIs.** If you're unsure, say so or ask me.
- **Stay within Day 2 scope.** No streaming (Day 3) and no JSON schemas (Day 4).
- Keep a casual, friendly tone without filler.

---

## About me

- Software Engineer at Lenze, Kolkata. I work on Windows with PowerShell and Python venvs.
- I know Go, Angular, Python/FastAPI, SQLite, Modbus TCP, and REST.
- My domain is Lenze drives (i550), a Drive Communication Service, and a pymodbus simulator.
- My goal is to become an AI Engineer who builds production systems on top of LLMs.

## Where I am

- **Day 1 is done:** I set up a venv in `ai-learning/`, installed `openai`, and got `day1.py` to print a reply.
- My provider and model come from environment variables (`OPENAI_API_KEY`, optionally `OPENAI_BASE_URL`, and `MODEL`). Ask me which provider I used: OpenAI, Ollama, or Azure OpenAI.

---

## Today's goal

| # | Concept | Done when |
|---|---|---|
| 1 | Temperature 0 vs 1 | I can see the difference in the outputs |
| 2 | System message | The model answers as a Lenze drive expert |
| 3 | Token usage | Input, output, and total token counts print |
| 4 | Notes | I've written 3 lines of notes |

---

## Step 0: Open the session (1 min)

```powershell
cd ai-learning
.\.venv\Scripts\Activate.ps1
# Re-set your env vars if this is a new terminal (same as Day 1)
echo $env:MODEL
```

✅ This step is done when the model name prints.

---

## Step 1: Temperature 0 vs 1 (10 min)

**Idea:** Temperature controls randomness.
- **0** gives focused, mostly repeatable answers.
- **1** gives more varied answers.

Create `day2_temperature.py`:

```python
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
```

Run it:

```powershell
python day2_temperature.py
```

✅ **Done when:** you notice that temp=0 answers stay similar while temp=1 answers vary.

**Notes:**
- Temperature 0 makes answers *mostly* the same, but it doesn't guarantee they'll be identical.
- Some models (for example, certain reasoning models) reject or ignore `temperature`. If you get an error about it, tell the AI and switch to a different model.

**Rule of thumb:** use **0** for commands and parsing (like setting the drive frequency) and **~0.7–1** for creative text.

---

## Step 2: System message (10 min)

**Idea:** The `system` message sets the model's role and rules. The `user` message is the question.

Create `day2_system.py`:

```python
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
```

Run it:

```powershell
python day2_system.py
```

✅ **Done when:** the second answer is shorter, more focused, and uses bullet points.

**Try this (optional):** change the system message to `"Answer only in one sentence."` and run the script again.

⚠️ The model doesn't actually know your i550 manual. It can sound confident and still be wrong. You'll fix that with RAG in Weeks 6–9.

---

## Step 3: Print token usage (5 min)

**Idea:** You pay for tokens and they also count against limits. A token is roughly ¾ of an English word.
- `prompt_tokens` = input (system + user messages)
- `completion_tokens` = output (the reply)

Add this at the end of `day2_system.py`, or create `day2_tokens.py`:

```python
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
```

Run it:

```powershell
python day2_tokens.py
```

✅ **Done when:** you see three token counts.

**Quick experiment:** make the system message longer and run the script again. Check which number goes up.

If `resp.usage` is `None` with your provider, tell the AI. Don't guess a workaround.

---

## Step 4: Notes (5 min)

Create or append to `notes.md`:

```markdown
## Day 2
- Temperature: 0 = ____, 1 = ____. For drive commands I'll use ____.
- System message changed the answer by: ____
- Token usage for my test: in=__ out=__ total=__
```

---

## Day 2 checklist

- [ ] `day2_temperature.py` runs and shows the difference between 0 and 1
- [ ] `day2_system.py` shows the effect of the system message
- [ ] Token usage prints
- [ ] `notes.md` is updated

**Stop here.** Day 3 covers streaming.
