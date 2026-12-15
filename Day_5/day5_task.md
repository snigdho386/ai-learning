# AI Learning | Week 1, Day 5: Handle Bad and Unclear Input (Python)

## Context for the AI assistant

I am a software engineer at Lenze (Go, Angular, Python/FastAPI, SQLite, REST, Modbus TCP). I work on Windows PowerShell. I'm learning to build production systems on top of LLMs. **All AI learning exercises are in Python.**

**Teaching rules:**
- Help me complete **Day 5 only**. Do not introduce retries, timeouts, tool calling, RAG or agents yet.
- Keep replies short and simple. One step at a time.
- Give exact PowerShell commands and complete code with file names.
- Wait for my `done`, `passed`, or error output before moving on.
- Don't guess APIs. If unsure, say so and ask for the error.
- Budget: 25 minutes build + 5 minutes notes.

## Where I am

- Day 1: First LLM call ✅
- Day 2: Temperature, system message, token usage ✅
- Day 3: Streaming with Ollama ✅
- Day 4: Structured JSON output + Pydantic validation ✅
- **Day 5: Handle bad and unclear input ← today**

Provider: **Ollama** via the OpenAI-compatible endpoint, model `llama3.2`.

## Today's objective

Day 4 assumed every input is a valid frequency command. Real users type anything. Today the model must be allowed to say "I can't map this" instead of inventing a command.

- "set frequency to 25 Hz" → {"action":"set_frequency","value":25,"unit":"Hz"}
- "what's the weather?" → {"action":"unknown","value":null,"unit":null}

**Key idea:** give the model a safe way out. If the schema only allows `set_frequency`, the model is forced to make one up, even for nonsense. That's how a chatbot accidentally writes a setpoint.

## Step 1: Activate venv and set env vars

```powershell
cd ai-learning
.\.venv\Scripts\Activate.ps1
$env:OPENAI_API_KEY = "ollama"
$env:OPENAI_BASE_URL = "http://localhost:11434/v1"
$env:MODEL = "llama3.2"
```

## Step 2: Create `day5.py`

```python
import os, json
from typing import Literal, Optional
from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError, model_validator

client = OpenAI()

class DriveCommand(BaseModel):
    action: Literal["set_frequency", "unknown"]
    value: Optional[float] = Field(default=None, ge=0, le=599)
    unit: Optional[Literal["Hz"]] = None

    @model_validator(mode="after")
    def check_consistency(self):
        if self.action == "set_frequency" and (self.value is None or self.unit != "Hz"):
            raise ValueError("set_frequency needs a value and unit 'Hz'")
        return self

schema = {
    "type": "object",
    "properties": {
        "action": {"type": "string", "enum": ["set_frequency", "unknown"]},
        "value": {"type": ["number", "null"]},
        "unit": {"type": ["string", "null"], "enum": ["Hz", None]},
    },
    "required": ["action", "value", "unit"],
    "additionalProperties": False,
}

SYSTEM = (
    "Convert the user's drive command to JSON. "
    "Only use set_frequency if the user clearly asks to set a frequency in Hz. "
    "For anything else (other units, questions, unclear text) use action 'unknown' "
    "with value null and unit null. Output only JSON."
)

def parse(user_text: str) -> str:
    resp = client.chat.completions.create(
        model=os.environ["MODEL"],
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": user_text},
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {"name": "drive_command", "schema": schema},
        },
    )
    raw = resp.choices[0].message.content
    try:
        cmd = DriveCommand(**json.loads(raw))
    except (json**SONDecodeError, ValidationError) ** e:
        return f"REJECTED  ra**{raw}  err={type(e).__name__}"
  **if cmd.action == "unknown":
     ** return f"UNKNOWN   raw={raw}"
  **return f"VALID     {cmd.value} {c**.unit}"

TESTS = [
    ("set frequency to 25 Hz",       "VALID"),
  **("run the motor at fifty hertz", **ALID"),
    ("set frequency to 90**Hz",      "REJECTED"),
    ("set **eed to 1500 rpm",        "UNKNOWN**,
    ("what's the weather today?**    "UNKNOWN"),
    ("stop the dr**e",               "UNKNOWN"),
]

**r text, expected in TESTS:
    re**lt = parse(text)
    ok = "PASS" ** result.startswith(expected) else**FAIL"
    print(f"[{ok}] {text!r:**} -> {result}")
```

Note: this c**e hasn't been run yet. Treat the **rst run as the real test.

## Ste**3: Run

```powershell
python day5.py
```

## Definition of done

- All 6 lines print `[PASS]`.
- If some print `FAIL`, note which ones, tighten the system prompt once, and re-run. Don't spend more than 10 minutes chasing a small model.

## If it fails with an error

Paste the full error (and `ollama --version` if it's an API error). Debug only that issue.

## Step 4: Five-minute notes

Create `notes/day5.md`:

- Which tests failed on the first run:
- Did the prompt change fix them?
- Why does an "unknown" action matter for a drive?

## Start here: message to the AI

> We are on Week 1, Day 5. Follow this file. Give me only Step 1, then wait for my response. Stop once the tests are run and I've written my notes.

## Not part of Day 5

Retries and timeouts in Python (weekend), tool calling (Weeks 4–5).
