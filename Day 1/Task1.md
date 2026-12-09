# AI Learning | Week 1, Day 1

## Context for the AI assistant

I am a software engineer at Lenze. I know Go, Angular, Python/FastAPI, SQLite, REST APIs and Modbus TCP. I use Windows PowerShell. My goal is to become an AI engineer who builds production applications using LLMs, not an ML researcher.

**Teaching rules:**
- Help me complete **Day 1 only**. Do not introduce streaming, temperature, JSON schemas, Go, agents or RAG yet.
- Keep explanations short, use simple language, and give one step at a time.
- Give exact PowerShell commands and complete code with file names.
- Wait for my `done`, `passed`, or error output before advancing.
- Do not assume I have credentials or that any particular API is available.
- Prefer a small example related to variable-frequency drives (VFDs).
- Budget: 25 minutes hands-on and 5 minutes of notes.

## Today's objective

Make **one successful LLM API call from Python** and print the model's answer in the terminal.

**Definition of done:** Running `python day1.py` prints a response to: `In one sentence, what does a variable-frequency drive do?`

## Step 1: Choose a provider

Ask me to choose **one**:
1. OpenAI API with my own API key (requires API access/billing).
2. Ollama running locally (requires Ollama installed and a model downloaded).
3. Azure OpenAI via my organization (requires authorized endpoint, deployment and credentials).

Do not invent endpoints or deployment names. Do not ask me to paste secrets into chat. Adapt subsequent instructions to my chosen provider.

## Step 2: Create the project (PowerShell)

```powershell
mkdir ai-learning
cd ai-learning
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install openai
```

If activation is blocked by PowerShell execution policy, show me how to run `.\.venv\Scripts\python.exe` directly rather than requiring a system-wide policy change.

## Step 3: Configure provider

For **OpenAI API** (example model; confirm availability in my account):

```powershell
$env:OPENAI_API_KEY = "<my-key>"
$env:MODEL = "gpt-4o-mini"
Remove-Item Env:OPENAI_BASE_URL -ErrorAction SilentlyContinue
```

For **Ollama**, after installing Ollama and downloading the model using `ollama pull llama3.2`:

```powershell
$env:OPENAI_API_KEY = "ollama"
$env:OPENAI_BASE_URL = "http://localhost:11434/v1"
$env:MODEL = "llama3.2"
```

For **Azure OpenAI**, first obtain the authorized endpoint, deployment name and authentication method; have the AI assistant supply the correct client configuration for those details. Do not reuse the standard OpenAI example unchanged.

Environment variables above apply to the current PowerShell session. Never commit API keys to Git.

## Step 4: Create `day1.py`

For the **OpenAI API or Ollama** choices:

```python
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
```

For Azure, ask the AI assistant to adapt this file after provider details are known.

## Step 5: Run and verify

```powershell
python day1.py
```

If it fails, paste the error **with secrets removed** and debug only that issue. Do not mark the task complete until the model response prints.

## Step 6: Five-minute notes

Create `notes/day1.md` with:

```markdown
# Day 1 Notes
- Provider and model:
- What worked:
- Error or lesson learned:
```

## Start here: message to the AI

> We are on Week 1, Day 1. Follow this README. Begin by helping me choose and configure one provider. Give me only the first step, then wait for my response. Keep the session within 30 minutes and stop once I can print one LLM response and write three lines of notes.

## Not part of Day 1

Temperature, system prompts, token usage, streaming, structured outputs, Go SDKs, retries and timeouts belong to later sessions.
