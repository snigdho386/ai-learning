# Day 5: Handle bad and unclear input

## Which tests failed on the first run
None. All 6 passed on the first run.

## Did the prompt change fix them?
No prompt change was needed.

## Why does an "unknown" action matter for a drive?
- If the schema only allows `set_frequency`, the model is forced to invent a command for any input, even "what's the weather?". On a drive, that could write a setpoint nobody asked for.
- `unknown` with null value and unit gives the model a safe way to say "I can't map this", and the code can simply do nothing.

## Other things I learned
- Two layers: the schema and prompt guide the model, and Pydantic independently validates the result. The model returned 90000 Hz for one test, and only Pydantic stopped it.
- A `model_validator` checks combinations of fields (set_frequency with no value or unit is rejected), which per-field rules can't catch.
- Never trust model output directly. Validate it, and always give the model a way to say "I don't know".