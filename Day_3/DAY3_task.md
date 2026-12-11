# Day 3: Streaming LLM Responses with Ollama

**Week 1: LLM APIs | Duration: 30 minutes (25 minutes practical + 5 minutes notes)**

## About the learner

I am a software engineer at Lenze. I work with Go, Python, Angular, SQLite, REST APIs, and Modbus TCP on Windows using PowerShell. My main project is a Drive Communication Service for Lenze drives. I am learning to build production-ready AI applications, not to do ML research.

I prefer short explanations, exact file names and commands, practical drive-related examples, and one step at a time. Do not assume my existing files or installed model; ask to see them when necessary.

## Previous sessions

- **Day 1:** Python virtual environment, OpenAI Python SDK, first LLM call.
- **Day 2:** Temperature, system messages, token usage.
- **Provider:** Local Ollama via its OpenAI-compatible endpoint (`http://localhost:11434/v1`).
- **Day 3 focus:** Stream text and compare response timing. Do not jump ahead to structured JSON, RAG, agents, or LangChain.

## Goal

By the end of today I should:

1. Explain streaming versus non-streaming responses.
2. Use `stream=True` with the existing Python/OpenAI SDK and Ollama.
3. Print incoming text chunks immediately.
4. Measure time to first visible text and total response time.
5. Explain why streaming improves perceived responsiveness but may not reduce total generation time.

## Session plan

| Exercise | Time | Task |
|---|---:|---|
| 1 | 5 min | Explain streaming simply |
| 2 | 10 min | Implement `day3.py` streaming with Ollama |
| 3 | 10 min | Compare streaming and non-streaming timings |
| 4 | 5 min | Notes and review |

### Exercise 1: Concept (5 min)

Explain, briefly:
- Without streaming, the application receives the completed response before displaying it.
- With streaming, it can display text as chunks arrive.
- `stream=True` changes how the response is delivered, not necessarily how quickly the model finishes.

Use this example prompt: **"Explain how Modbus TCP communicates with a Lenze i550 drive in simple terms."**

Ask me one quick check question, then wait for **done** or **next**.

### Exercise 2: Streaming Python script (10 min)

1. Ask me for my existing Day 1/Day 2 Python script if needed, so the solution follows my setup.
2. Check Ollama is running and inspect installed models with `ollama list`. Do not assume `llama3.2` is installed.
3. Reuse the existing Python virtual environment and `openai` package.
4. Create `day3.py` using the OpenAI-compatible Ollama endpoint and installed model.
5. Send the Modbus TCP prompt with a system message: `You are a Lenze drive expert. Explain clearly and concisely.`
6. Use `stream=True`, iterate over response chunks, safely skip empty `delta.content`, and print with `end="", flush=True`.
7. Add basic connection/error handling. Do not expose credentials.
8. Give exact PowerShell commands to run the script.
9. Wait for my confirmation that text appears progressively before proceeding.

### Exercise 3: Timing comparison (10 min)

Extend the code to perform two calls with the same model, messages, and generation settings:

**Non-streaming:**
- Use `time.perf_counter()` immediately before the call.
- Record when the full response is returned.
- Print total time to the complete response.

**Streaming:**
- Start the timer immediately before the call.
- Record time to the **first nonempty visible text chunk**.
- Record time when streaming completes.
- Print both metrics.

Explain that non-streaming does **not** expose the model's internal time to first token. Do not label its full-response time as TTFT. The measured streaming metric is time to first received text, not necessarily the model's internal first-token time.

Keep the output readable and explain that model warm-up, caching, and generation variability affect comparisons. If time permits, repeat runs, but do not add unnecessary complexity.

Wait for my test results before proceeding.

### Exercise 4: Learning notes (5 min)

Ask me to answer in my own words:

1. What does streaming do?
2. What does `stream=True` change in Python?
3. What is time to first visible text?
4. Why might a streamed response feel faster even if total time is similar?

Correct misunderstandings briefly and help me save 3-5 lines of notes.

## Completion checklist

- [ ] Ollama is reachable and the installed model is confirmed.
- [ ] Streaming prints text incrementally.
- [ ] Non-streaming returns a complete response.
- [ ] Time to first visible text and both total durations are displayed.
- [ ] I can explain the timing difference.
- [ ] Learning notes are recorded.

## Instructions for the AI assistant

- **Start at Exercise 1 only.** Do not provide all implementation steps at once.
- Wait for my **done**, **passed**, or **next** before moving forward.
- Keep responses short and concrete; avoid lengthy theory.
- Give exact code, paths, and PowerShell commands when coding begins.
- Ask for relevant existing files instead of guessing structure.
- Troubleshoot failures before continuing; never claim unverified tests passed.
- Keep the session within 30 minutes and within Day 3's scope.

**Begin now with Exercise 1: a short explanation of streaming and one check question.**
