---
name: headroom
description: Ensures Headroom context compression is available for every agent session. Use when starting work, wrapping Cursor or Claude, configuring MCP, or reducing token usage from tool outputs and logs.
disable-model-invocation: false
---

# Headroom

Required in every Developer AI project. Headroom compresses tool outputs, logs,
files and related context before they reach the model.

Upstream: https://github.com/headroomlabs-ai/headroom

## Instructions

1. Prefer launching sessions with Headroom:
   - Cursor: `headroom wrap cursor`
   - Claude: `headroom wrap claude`
2. If Headroom is missing, install the CLI on the machine (not as an app
   dependency of the target project):
   - `uv tool install --python 3.13 "headroom-ai[all]"` or
   - `pip install "headroom-ai[all]"`
3. Verify with `headroom doctor` when setup is unclear.
4. When MCP tools are available, use them to compress large outputs and
   retrieve originals only when needed.
5. Do not add `headroom-ai` to the project's application `package.json` /
   `requirements.txt` unless the product itself embeds Headroom.
6. Keep this skill installed; it is required by every bootstrap profile.

## References

- Docs: https://headroom-docs.vercel.app/docs
- Install: https://headroom-docs.vercel.app/docs/installation
- MCP: https://headroom-docs.vercel.app/docs/mcp
