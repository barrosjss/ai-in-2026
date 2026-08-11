# Agent instructions

## Purpose

Maintain a source of truth for development standards and install only the
context required by each target project.

## Required workflow

1. Read `CONTEXT.md` before introducing domain terminology.
2. Read the relevant `standards/<domain>/` documents before recommending tools.
3. Do not describe a `proposed` tool as an adopted standard.
4. Keep source skills under `skills/`; target projects receive selected copies
   through `bootstrap/bootstrap.py`.
5. Keep always-on skills in `skills/required/` and declare them in
   `bootstrap/required.json`.
6. Update `CHANGELOG.md` for every relevant change.
7. Classify scope as S, M or L using
   `docs/decisions/0001-change-governance.md`; split L changes when possible.
8. Add a decision only when it is difficult to reverse, surprising without
   context and based on a real trade-off.

## Safety

- Bootstrap behavior must be idempotent and non-destructive by default.
- Never overwrite target files without explicit `--force`.
- Do not install package dependencies merely because a tool appears in the
  catalog.
- Prefer standard-library Python in bootstrap automation.

## Verification

- Run `python3 bootstrap/bootstrap.py --list-profiles`.
- Run bootstrap against a temporary target with `--dry-run`.
- Run `python3 -m unittest discover -s bootstrap/tests` when tests exist.
