## Day 3
- Streaming: server sends the response in chunks as it generates; the app can display each chunk immediately.
- stream=True: create() returns an iterator of chunks; read chunk.choices[0].delta.content and skip empty values.
- Time to first visible text: time from sending the request to receiving the first non-empty text chunk (not the model's internal TTFT).
- Streaming improves perceived speed, not total generation time.
- My Ollama run (warm model): first text 0.05s vs full response about 11.6s; non-streaming 11.77s. The first run was slower (19.29s) because of a cold start.