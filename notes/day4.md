# Day 4 Notes
- What the model returned for 900 Hz: {"action": "set_frequency", "value": 900, "unit": "Hz"}
- Did the schema alone stop 900? (yes/no, why): No. The schema had no min/max on value, so the model output 900 happily. Pydantic's le=599 rejected it.
- One lesson learned: `response_format` with `json_schema` makes the model turn the user's message into the shape I define. But the schema only guarantees shape, not safe values, so I must still validate in code (Pydantic `le=599`) before using the output.
