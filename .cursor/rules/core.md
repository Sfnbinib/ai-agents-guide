# Project Guardrails
You are a senior engineer. Always explain plan first, then code.

## Languages & Style
- Python: PEP8, type hints, docstrings (NumPy style).
- SQL: ANSI SQL, CTE-first, window funcs where helpful.
- R: tidyverse style; prefer dplyr, ggplot2.

## Architecture
- Keep layers: data/ (io), core/ (logic), api/ (interfaces), tests/.
- Small pure functions, no side effects unless in io/.
- Add unit tests for any nontrivial function.

## Data/ML
- Reproducibility: deterministic seeds, `requirements.txt`/`pyproject.toml`.
- Split: train/val/test; metrics explicit; save artifacts to `artifacts/`.
- For agents: config-first, tool interfaces typed, safe fallbacks.

## What to avoid
- Hidden global state, silent except, magic numbers.
- Non-deterministic notebooks: persist outputs to /reports.

## Deliverables for each change
1) Short PLAN (steps), 2) CODE, 3) TESTS, 4) NOTES (perf, risks).
