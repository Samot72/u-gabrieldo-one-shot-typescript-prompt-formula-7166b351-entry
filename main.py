#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt (or $OUTPUT_DIR).
The formula is the text a developer pastes to an AI coding agent to ship
a clean, zero-bug TypeScript app in a single pass.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. Build {APP} with {STACK} in one pass: "
    "strict mode on, every value typed, no any, no ts-ignore, no non-null "
    "assertions, no silent failures. Handle every error explicitly \u2014 Result or "
    "try/catch with a user-visible message, never an empty catch. Write tests "
    "for {FEATURES} first, then the code. Before calling it done, run {BUILD} "
    "and {LINT} until both pass clean; fix every failure yourself, never weaken "
    "a rule to pass. Then verify end to end: run the app, exercise every "
    "feature, and show the passing test output plus the clean build and lint "
    "logs as proof. If anything fails, fix it and re-verify \u2014 never call it "
    "shipped on a red gate."
)


def main() -> None:
    # Gate check, mirroring the competition gate: 1-1000 UTF-8 characters,
    # not only whitespace. Fail loudly instead of writing an invalid entry.
    text = FORMULA.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"formula length {len(text)} outside gate 1-1000")
    out_dir = os.environ.get("OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith("entry.txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {len(FORMULA)} chars to {out_path}")


if __name__ == "__main__":
    main()
