---
name: react-ui
description: Selects React UI libraries from the project's curated catalog and applies them without unnecessary dependencies. Use when building React components, forms, styling, icons, accessibility, animations, highlights, or AI-agent UI affordances.
disable-model-invocation: true
---

# React UI

## Instructions

1. Read `.developer-ai/standards/ui-react/INDEX.md` and `LIBRARIES.md`.
2. Inspect existing dependencies and conventions before choosing a tool.
3. Prefer native HTML and CSS for simple behavior.
4. Select the smallest relevant capability:
   - accessible complex behavior: Radix UI or an existing shadcn/ui component;
   - editable application component: shadcn/ui;
   - utility styling: Tailwind CSS, only if already configured or approved;
   - icons: Lucide;
   - complex animation: Motion; use CSS for simple transitions;
   - highlight active component or AI-agent affordance: Border Beam Pulse;
   - occasional premium micro-interaction accent: Amicro (never as base UI);
   - non-trivial forms: React Hook Form;
   - runtime schemas: Zod.
5. Do not install the whole proposed stack.
6. Do not use Amicro as the platform component system; add only specific
   components when a deliberate visual accent is requested.
7. Preserve accessibility, keyboard behavior and reduced-motion preferences.
8. Mention when a selected tool is still `proposed`; project usage is evidence
   for later adoption, not automatic adoption.
