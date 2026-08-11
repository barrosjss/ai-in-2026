# Project agent instructions

This project uses a curated Developer AI profile.

1. Read `.developer-ai/manifest.json` before selecting shared guidance.
2. Keep required skills installed; Headroom belongs in every project session.
3. Load only the additional skills and standards relevant to the current task.
4. Treat tools marked `proposed` as candidates, not mandatory dependencies.
5. Do not add packages merely because they appear in the catalog.
6. Keep project-specific architecture and conventions in this repository.
7. Use `pnpm` as the only package manager in projects with a `package.json`;
   never run `npm` or `yarn` here. See
   `.developer-ai/standards/tooling/pnpm.md`.

Run the `apply-standards` skill when initializing or reviewing the tool stack.
Prefer `headroom wrap cursor` or `headroom wrap claude` for agent sessions.
