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