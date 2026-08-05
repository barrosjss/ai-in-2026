# Developer AI

Fuente de conocimiento para mantener un estándar personal de desarrollo de
software, compartirlo con Cursor y Claude, y aplicar a cada proyecto únicamente
las herramientas y skills que necesita.

## Componentes

- [`standards/`](standards/INDEX.md): catálogo razonado de herramientas.
- [`skills/`](skills/INDEX.md): skills reutilizables y una skill orquestadora.
- [`bootstrap/`](bootstrap/README.md): instalación selectiva y repetible.
- [`docs/architecture.md`](docs/architecture.md): límites y flujo del sistema.
- [`docs/decisions/`](docs/decisions/README.md): decisiones técnicas duraderas.
- [`CHANGELOG.md`](CHANGELOG.md): registro de cambios relevantes del estándar.
- [`CONTEXT.md`](CONTEXT.md): lenguaje común del repositorio.

## Inicio rápido

Previsualiza la configuración de un proyecto React:

```bash
python3 bootstrap/bootstrap.py \
  --profile react-web \
  --target ../mi-proyecto \
  --agents cursor,claude \
  --dry-run
```

Si el resultado es correcto, elimina `--dry-run`. El comando no sobrescribe
archivos existentes salvo que se use `--force`.

## Cómo adoptar una herramienta

1. Crear o actualizar su ficha en `standards/<dominio>/`.
2. Mantenerla como `proposed` mientras se evalúa.
3. Cambiarla a `adopted` cuando exista experiencia suficiente y un motivo claro.
4. Añadirla al perfil de bootstrap solo si todos los proyectos de ese perfil la
   necesitan.
5. Registrar el cambio en `CHANGELOG.md`.
6. Crear una decisión cuando el cambio sea costoso de revertir, sorprendente y
   producto de una disyuntiva real.

## Estado inicial

Las librerías de UI React incluidas son candidatas propuestas. No representan
una adopción definitiva hasta que se actualice expresamente su estado.
