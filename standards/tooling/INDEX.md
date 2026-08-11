# Tooling

Herramientas de apoyo al desarrollo. Incluye utilidades instalables y
herramientas web de recursos. No son dependencias de runtime.

## Tipos

| Tipo | Descripción |
| --- | --- |
| `web-resource` | Servicio o sitio usado para obtener assets o datos de apoyo |
| `cli` | Herramienta de línea de comandos |
| `ide` | Extensión o integración de entorno |

## Candidatos

| Área | Herramienta | URL | Tipo | Estado |
| --- | --- | --- | --- | --- |
| Iconos de apps | AppIcons.co | https://appicons.co/ | web-resource | proposed |
| Compresión de contexto | Headroom | https://github.com/headroomlabs-ai/headroom | cli | adopted |
| Gestión de paquetes | [pnpm](pnpm.md) | https://pnpm.io/ | cli | adopted |

## Headroom

- **Estado:** adopted
- **Tipo:** cli / proxy / MCP
- **URL:** https://github.com/headroomlabs-ai/headroom
- **Alcance:** requerida en todos los proyectos (sesión de agente).
- **Sirve para:** comprimir salidas de tools, logs, archivos y contexto antes de
  enviarlos al modelo, reduciendo tokens sin cambiar las respuestas.
- **Razón:** es la capa estándar de eficiencia para Cursor y Claude; se espera
  en cada proyecto materializado por bootstrap.
- **Instalación:** en la máquina del desarrollador (`uv tool install` /
  `pip install "headroom-ai[all]"`), no como dependencia de runtime de la app.
- **Uso preferido:** `headroom wrap cursor` o `headroom wrap claude`.
- **No usar cuando:** la sesión no puede wrapearse y no hay MCP disponible;
  entonces continuar sin bloquear el trabajo y reportar la ausencia.

## Criterios de evaluación

- Ahorra trabajo repetido frente a buscar el recurso a mano.
- No introduce dependencia de runtime en el proyecto destino.
- Deja claros límites legales, de marca y de atribución.
- Tiene una alternativa razonable documentada cuando no aplique.
