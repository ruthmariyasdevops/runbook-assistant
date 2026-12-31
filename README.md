# Runbook Assistant

A personal practice project that answers from my own runbooks (RAG).

## How it works
Question -> embedding -> closest runbook -> cut-off 0.55 -> AI answer with source

## Test results
Search test: 5 of 6 passed.
"server is not working" matched the port runbook (0.641).
The AI then answered "not found", so no wrong steps were given.

## What I learned
- Word search misses the same meaning in different words.
- A score cut-off alone is not enough.

## Limits
- Only three short runbooks.
- Creates embeddings again on every question.
- Tests check the search, not the AI answer.