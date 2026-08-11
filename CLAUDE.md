# Claude project guidance

Follow [`AGENTS.md`](AGENTS.md) as the canonical repository instructions.

When working in this repository:

- Use `CONTEXT.md` for canonical terminology.
- Treat `standards/` as knowledge and `skills/` as executable agent guidance.
- A catalog entry does not authorize dependency installation.
- Invoke the `apply-standards` skill when selecting context for a project.
- Keep Headroom as a required skill for every profile via
  `bootstrap/required.json`.
- Use `bootstrap/bootstrap.py` to materialize a profile; do not copy the entire
  skill library manually.
- Record relevant changes in `CHANGELOG.md` and respect the S/M/L policy in
  `docs/decisions/0001-change-governance.md`.

Claude-specific files generated in target projects are adapters. Shared policy
must remain in this repository rather than diverging between Claude and Cursor.
