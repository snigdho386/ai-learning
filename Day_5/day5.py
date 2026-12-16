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
    except (json.JSONDecodeError, ValidationError) as e:
        return f"REJECTED  raw={raw}  err={type(e).__name__}"
    if cmd.action == "unknown":
        return f"UNKNOWN   raw={raw}"
    return f"VALID     {cmd.value} {cmd.unit}"

TESTS = [
    ("set frequency to 25 Hz",       "VALID"),
    ("run the motor at fifty hertz", "VALID"),
    ("set frequency to 90000 Hz",    "REJECTED"),
    ("set speed to 1500 rpm",        "UNKNOWN"),
    ("what's the weather today?",    "UNKNOWN"),
    ("stop the drive",               "UNKNOWN"),
]

for text, expected in TESTS:
    result = parse(text)
    ok = "PASS" if result.startswith(expected) else "FAIL"
    print(f"[{ok}] {text!r:35} -> {result}")