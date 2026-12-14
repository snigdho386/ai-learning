# AI Learning | Week 1, Day 4: Structured JSON Output

## Context for the AI assistant

I am a software engineer at Lenze (Go, Angular, Python/FastAPI, SQLite, REST, Modbus TCP). I work on Windows PowerShell. I'm learning to build production systems on top of LLMs.

**Teaching rules:**
- Help me complete **Day 4 only**. Do not introduce Go, tool calling, retries, RAG or agents yet.
- Keep replies short and simple. One step at a time.
- Give exact PowerShell commands and complete code with file names.
- Wait for my `done`, `passed`, or error output before moving on.
- Don't guess APIs. If unsure (e.g. whether my Ollama version supports `json_schema`), say so and ask for the error or version.
- Budget: 25 minutes build + 5 minutes notes.

## Where I am

- Day 1: First LLM call from Python ✅
- Day 2: Temperature, system message, token usage ✅
- Day 3: Streaming with Ollama ✅
- **Day 4: Structured JSON output ← today**

Provider: **Ollama** via the OpenAI-compatible endpoint, model `llama3.2`.

## Today's objective

Turn natural language into a validated drive command:

```
"set frequency to 25 Hz"  →  {"action":"set_frequency","value":25,"unit":"Hz"}
```

Then validate it in code: `value` must be between **0 and 599**.

**Key idea:** the schema enforces the **shape**; my code enforces **safety**. Never trust model output without validation.

## Step 1: Activate venv and set env vars

```powershell
cd ai-learning
.\.venv\Scripts\Activate.ps1
$env:OPENAI_API_KEY = "ollama"
$env:OPENAI_BASE_URL = "http://localhost:11434/v1"
$env:MODEL = "llama3.2"
```

## Step 2: Create `day4.py`

```python
import os, json, sys
from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError
from typing import Literal

client = OpenAI()

# What we accept in code (validation)
class DriveCommand(BaseModel):
    action: Literal["set_frequency"]
    value: float = Field(ge=0, le=599)
    unit: Literal["Hz"]

# What we ask the model to produce (schema)
schema = {
    "type": "object",
    "properties": {
        "action": {"type": "string", "enum": ["set_frequency"]},
        "value": {"type": "number"},
        "unit": {"type": "string", "enum": ["Hz"]},
    },
    "required": ["action", "value", "unit"],
    "additionalProperties": False,
}

user_text = sys.argv[1] if len(sys.argv) > 1 else "set frequency to 25 Hz"

resp = client.chat.completions.create(
    model=os.environ["MODEL"],
    temperature=0,
    messages=[
        {"role": "system", "content": "Convert the user's drive command to JSON. Output only JSON."},
        {"role": "user", "content": user_text},
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {"name": "drive_command", "schema": schema},
    },
)

raw = resp.choices[0].message.content
print("RAW:", raw)

try:
    cmd = DriveCommand(**json.loads(raw))
    print("VALID:", cmd)
except (json.JSONDecodeError, ValidationError) as e:
    print("REJECTED:", e)
```

`pydantic` comes installed with `openai`, so no extra install should be needed.

## Step 3: Run 3 tests

```powershell
python day4.py "set frequency to 25 Hz"
python day4.py "run the motor at 50 hertz"
python day4.py "set frequency to 900 Hz"
```

## Definition of done

- Test 1 → `VALID`
- Test 2 → `VALID`
- Test 3 → `REJECTED` (900 > 599)

## If it fails

Paste the full error plus the output of `ollama --version`. Debug only that issue. Do not mark the day complete until all 3 tests behave as expected.

## Step 4: Five-minute notes

Create `notes/day4.md`:

```markdown
# Day 4 Notes
- What the model returned for 900 Hz:
- Did the schema alone stop 900? (yes/no, why)
- One lesson learned:
```

## Start here: message to the AI

> We are on Week 1, Day 4. Follow this file. Give me only Step 1, then wait for my response. Stop once all 3 tests pass and I've written my notes.

## Not part of Day 4

Go port (Day 5), retries and timeouts (weekend), tool calling (Weeks 4–5).
