# Changelog

Todos los cambios relevantes de este estándar se documentan aquí.

El formato sigue [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) y las
versiones publicadas siguen [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Arquitectura inicial del hub de estándares.
- Catálogo de librerías candidatas para UI React.
- Dominio `tooling` y distinción entre librerías y herramientas web de recursos.
- Candidato [AppIcons.co](https://appicons.co/) para descargar iconos de apps de terceros.
- Candidato [Border Beam](https://beam.jakubantalik.com/pulse) (`border-beam`) para resaltar componentes y señales de agentes en UI React.
- Candidato [Amicro](https://amicro.vercel.app/) para microinteracciones premium de uso selectivo (no sistema base de UI).
- [Headroom](https://github.com/headroomlabs-ai/headroom) como skill/tooling requerido en todos los proyectos (`bootstrap/required.json`).
- [pnpm](https://pnpm.io/) como gestor de paquetes adoptado y requerido en todo proyecto con `package.json`, por seguridad de la cadena de suministro y sostenibilidad de versiones ([decisión 0002](docs/decisions/0002-pnpm-como-gestor-de-paquetes.md)).
- Configuración de skills de ingeniería en `docs/agents/` (issue tracker, etiquetas de triage y documentos de dominio).
- Dominio `web-performance` para APIs de plataforma y técnicas de velocidad percibida.
- Candidato [Speculation Rules API](standards/web-performance/speculation-rules.md) para navegación instantánea sin librerías, con el diferido de analítica como requisito.
- Skill orquestadora `apply-standards`.
- Bootstrap selectivo para Cursor y Claude.
- Política de decisiones y tamaño de cambios.
- Guías raíz `AGENTS.md` y `CLAUDE.md`.

[Unreleased]: https://github.com/barrosjss/developer-ai/commits/main
