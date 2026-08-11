# Catálogo de skills

Este directorio es la fuente de verdad. Las skills se copian selectivamente a
los proyectos destino; no deben instalarse todas de manera global.

## Skills requeridas

Se instalan en **todos** los perfiles vía `bootstrap/required.json`.

- [`headroom`](required/headroom/SKILL.md): capa de compresión de contexto para
  sesiones Cursor/Claude. Upstream:
  https://github.com/headroomlabs-ai/headroom

## Meta skills

- [`apply-standards`](meta/apply-standards/SKILL.md): determina el perfil y
  limita el contexto a los estándares aplicables.

## Skills de dominio

- [`react-ui`](library/react-ui/SKILL.md): selección e implementación de
  librerías UI React según el catálogo.

## Convenciones

- Una skill por directorio, con `SKILL.md` como entrada.
- `skills/required/` es obligatorio en cada bootstrap; el resto es selectivo.
- `disable-model-invocation: true` por defecto salvo skills requeridas que
  deban estar disponibles de inmediato.
- Instrucciones concisas en `SKILL.md`; referencias extensas en archivos
  adyacentes.
- Ninguna skill instala herramientas sin comprobar primero la necesidad del
  proyecto y obtener autorización para cambios de dependencias. El CLI de
  Headroom se instala en la máquina del desarrollador, no como dependencia de
  la aplicación.
