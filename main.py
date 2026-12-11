#!/usr/bin/env python3
"""Emit one agent standup status, after checking it fits the gate."""

import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Standup:
    shipped: str
    today: str
    blocked: str

    def render(self) -> str:
        return f"Shipped: {self.shipped} Today: {self.today} Blocked: {self.blocked}"


STATUS = Standup(
    shipped="deduped 4,096 retries.",
    today="teaching 12 subagents brevity.",
    blocked="all 12 filed 9,000-token standup updates about brevity.",
)

MAX_CHARS = 160


def validate(line: str) -> str:
    if not line.strip():
        raise ValueError("standup line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("standup line must stay on one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"standup line is {len(line)} chars; gate is {MAX_CHARS}")
    for label in ("Shipped:", "Today:", "Blocked:"):
        if label not in line:
            raise ValueError(f"missing {label} section")
    return line


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    line = validate(STATUS.render())
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
