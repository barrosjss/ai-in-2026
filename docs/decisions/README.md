# Registro de decisiones

Las decisiones explican elecciones duraderas que serían difíciles de entender
observando únicamente los archivos actuales.

## Cuándo crear una decisión

Debe cumplir las tres condiciones:

1. Es costosa de revertir.
2. Resultaría sorprendente sin contexto.
3. Surge de una disyuntiva real entre alternativas.

Las mejoras ordinarias solo requieren una entrada en `CHANGELOG.md`.

## Formato y estados

Nombre: `NNNN-titulo-en-kebab-case.md`.

Estados permitidos: `proposed`, `accepted`, `superseded`, `rejected`.

Cada documento contiene: contexto, decisión, alternativas consideradas,
consecuencias y referencias. Una decisión aceptada no se reescribe para cambiar
la historia; se crea otra que la reemplaza.

## Índice

- [0001 — Gobierno de cambios y changelog](0001-change-governance.md) — accepted
- [0002 — pnpm como gestor de paquetes](0002-pnpm-como-gestor-de-paquetes.md) — accepted
