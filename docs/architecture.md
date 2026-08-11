# Arquitectura

## Objetivo

Separar conocimiento, instrucciones ejecutables y materialización para que el
catálogo pueda crecer sin inyectar todo su contenido en cada agente o proyecto.

## Capas

### Catálogo (`standards/`)

Fuente de conocimiento legible por personas. Explica qué resuelve cada
herramienta, por qué podría ser estándar y cuándo no usarla. No ejecuta
instalaciones.

### Skills fuente (`skills/`)

Instrucciones operativas para agentes. `library/` contiene capacidades de
dominio, `meta/` contiene coordinación y `required/` contiene skills que
bootstrap instala siempre. Un perfil referencia skills concretas adicionales;
`bootstrap/required.json` se fusiona en todos los perfiles.

### Perfiles (`bootstrap/profiles/`)

Manifiestos declarativos que relacionan una clase de proyecto con estándares y
skills. Son el límite de selección y la base reproducible del bootstrap.

### Materialización (`bootstrap/bootstrap.py`)

Copia la selección a un proyecto destino y crea
`.developer-ai/manifest.json`. Realiza validación previa, no sobrescribe por
defecto y puede previsualizarse con `--dry-run`.

### Adaptadores de agente

Cursor recibe skills en `.cursor/skills/`; Claude en `.claude/skills/`. Ambos
comparten el mismo contenido fuente. `AGENTS.md` contiene instrucciones
canónicas y `CLAUDE.md` añade únicamente adaptación específica.

## Flujo

1. Una herramienta entra al catálogo como `proposed`.
2. La experiencia de proyectos reales aporta evidencia.
3. Si se adopta, se actualizan ficha y changelog.
4. Una skill encapsula el uso repetible cuando aporta valor.
5. Si la skill es transversal, se declara en `bootstrap/required.json`.
6. Si es de dominio, un perfil la referencia solo cuando aplica.
7. Bootstrap materializa el perfil y el agente consulta el manifiesto local.

## Invariantes

- Catálogo no equivale a instalación.
- Un perfil instala una selección cerrada más las skills requeridas.
- Los proyectos pueden conservar reglas propias.
- La automatización es idempotente y no destructiva por defecto.
- El changelog registra cambios relevantes del estándar.
