---
name: apply-standards
description: Selects and applies only the development standards and skills declared by a project profile. Use when initializing a project, reviewing its tool stack, or deciding which shared skills belong in it.
disable-model-invocation: true
---

# Apply standards

## Instructions

1. Look for `.developer-ai/manifest.json` in the project root.
2. If it exists, use its profile, standards and skills as the allowed context.
3. Treat `required_skills` from the manifest as always in scope.
4. If it does not exist, inspect the project without modifying it and propose
   the closest available profile. Ask before running bootstrap.
5. Read only the copied documents under `.developer-ai/standards/` that apply to
   the current task.
6. Distinguish `proposed` tools from `adopted` standards.
7. Do not install every catalog entry. Add a dependency only when the requested
   feature needs it and the project does not already provide an equivalent.
8. When changing the selected profile, run the source repository bootstrap
   rather than manually copying skills.

## Report

State briefly:

- detected profile;
- required skills present;
- standards consulted;
- skills relevant to the task;
- dependency changes proposed or performed;
- any divergence from the profile.
