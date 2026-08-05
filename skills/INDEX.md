# Catálogo de skills

Este directorio es la fuente de verdad. Las skills se copian selectivamente a
los proyectos destino; no deben instalarse todas de manera global.

## Meta skills

- [`apply-standards`](meta/apply-standards/SKILL.md): determina el perfil y
  limita el contexto a los estándares aplicables.

## Skills de dominio

- [`react-ui`](library/react-ui/SKILL.md): selección e implementación de
  librerías UI React según el catálogo.

## Convenciones

- Una skill por directorio, con `SKILL.md` como entrada.
- `disable-model-invocation: true` por defecto; el perfil o el usuario decide
  cuándo cargarla.
- Instrucciones concisas en `SKILL.md`; referencias extensas en archivos
  adyacentes.
- Ninguna skill instala herramientas sin comprobar primero la necesidad del
  proyecto y obtener autorización para cambios de dependencias.
