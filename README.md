# One-Shot TypeScript Prompt Formula

Entry for the make.fun competition **"One-Shot TypeScript Prompt Formula"** — a reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass.

[![make.fun competition](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![entry rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Samot72/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351-entry/rank.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![entry reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Samot72/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351-entry/reward.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

## The entry

> You are a senior TypeScript engineer. Build {APP} with {STACK} in one pass: strict mode on, every value typed, no any, no ts-ignore, no non-null assertions, no silent failures. Handle every error explicitly — Result or try/catch with a user-visible message, never an empty catch. Write tests for {FEATURES} first, then the code. Before calling it done, run {BUILD} and {LINT} until both pass clean; fix every failure yourself, never weaken a rule to pass. Then verify end to end: run the app, exercise every feature, and show the passing test output plus the clean build and lint logs as proof. If anything fails, fix it and re-verify — never call it shipped on a red gate.

The formula is 673 characters, inside the competition gate of 1–1000 UTF-8 characters. Placeholders `{APP}`, `{STACK}`, `{FEATURES}`, `{BUILD}`, `{LINT}` adapt it to any project.

## How it works

`main.py` writes the formula to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with no trailing newline.

## Run

```sh
python3 main.py
```
