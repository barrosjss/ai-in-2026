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

## Agent skills

### Issue tracker

Issues live as GitHub issues in `barrosjss/developer-ai`, managed with the `gh`
CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

The five canonical triage roles, used verbatim as label strings. See
`docs/agents/triage-labels.md`.

### Domain docs

Single-context: `CONTEXT.md` at the root and ADRs in `docs/decisions/`. See
`docs/agents/domain.md`.
