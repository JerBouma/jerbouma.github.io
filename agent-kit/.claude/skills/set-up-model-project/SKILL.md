---
name: set-up-model-project
description: Set up a new Python financial modelling project with the standard structure, dependency management, linters, tests and agent instructions. Use when starting a new model or repository.
---

# Setting up a model project

1. **Start from the starter project** this file came in: `git init`, then `uv sync`.
2. **Name the first topic** after what it calculates and copy `model/score/` and
   `tests/score/` for it. Delete the example once the first real topic works.
3. **Fill in `AGENTS.md`:** replace every placeholder with the project's own name and domain
   rules.
4. **Run** `uv run pytest` and `uv run ruff check` to confirm everything works, then make the
   first commit.
