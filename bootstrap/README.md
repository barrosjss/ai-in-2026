# Bootstrap

CLI sin dependencias externas que materializa un perfil en un proyecto destino.

## Uso

```bash
python3 bootstrap/bootstrap.py --list-profiles

python3 bootstrap/bootstrap.py \
  --profile react-web \
  --target ../mi-app \
  --agents cursor,claude \
  --dry-run
```

Elimina `--dry-run` para escribir. El proceso:

1. copia los estándares seleccionados a `.developer-ai/standards/`;
2. copia solo las skills del perfil a `.cursor/skills/`, `.claude/skills/` o
   ambos;
3. crea `.developer-ai/manifest.json`;
4. añade `AGENTS.md` y, cuando aplica, `CLAUDE.md`.

Es idempotente: un segundo uso no modifica archivos idénticos. Si encuentra un
archivo diferente, aborta antes de escribir. `--force` permite reemplazarlo
intencionalmente.

## Skills y estándares requeridos

`bootstrap/required.json` se fusiona en **todos** los perfiles. Hoy incluye la
skill `headroom` y el índice de tooling. No hace falta repetirlos en cada
perfil.

## Crear un perfil

Añade `profiles/<nombre>.json`:

```json
{
  "name": "nombre",
  "description": "Cuándo usar este perfil.",
  "catalog": "URL del repositorio",
  "skills": ["meta/apply-standards", "library/otra-skill"],
  "standards": ["standards/dominio/INDEX.md"]
}
```

Las rutas se validan para impedir que un perfil lea fuera del catálogo.
