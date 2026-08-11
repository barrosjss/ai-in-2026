# Domain Docs

How the engineering skills should consume this repo's domain documentation when exploring the codebase.

This is a **single-context** repo.

## Before exploring, read these

- **`CONTEXT.md`** at the repo root — the canonical glossary for this repository.
- **`docs/decisions/`** — this repo's ADR directory. Read the decisions that
  touch the area you're about to work in. (Note: the skill templates call this
  `docs/adr/`; here it is `docs/decisions/`, with `docs/decisions/README.md`
  describing the format.)
- **`AGENTS.md`** — the canonical repository instructions, which `CLAUDE.md`
  defers to.

If any of these files don't exist, **proceed silently**. Don't flag their absence; don't suggest creating them upfront. The `/domain-modeling` skill (reached via `/grill-with-docs` and `/improve-codebase-architecture`) creates them lazily when terms or decisions actually get resolved.

## File structure

```
/
├── AGENTS.md               ← canonical agent instructions
├── CLAUDE.md               ← Claude adapter, points at AGENTS.md
├── CONTEXT.md              ← glossary
├── docs/
│   ├── agents/             ← this directory: skill configuration
│   └── decisions/          ← ADRs
│       ├── README.md
│       └── 0001-change-governance.md
├── bootstrap/
├── skills/
└── standards/
```

If this repo ever splits into multiple contexts, add a `CONTEXT-MAP.md` at the
root pointing at one `CONTEXT.md` per context, and update this file.

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in `CONTEXT.md`. Don't drift to synonyms the glossary explicitly avoids.

`CONTEXT.md` is written in Spanish and each entry carries an explicit _Evitar_
list — those are banned synonyms, not suggestions. In particular, keep
**Estándar** and **Candidato** distinct: never describe a `proposed` tool as an
adopted standard.

If the concept you need isn't in the glossary yet, that's a signal — either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`).

## Adding a decision

Per `AGENTS.md`, add a decision to `docs/decisions/` only when it is difficult
to reverse, surprising without context, and based on a real trade-off.

## Flag ADR conflicts

If your output contradicts an existing decision, surface it explicitly rather than silently overriding:

> _Contradicts `0001-change-governance` (S/M/L scope policy) — but worth reopening because…_
