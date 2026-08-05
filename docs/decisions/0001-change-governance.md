# 0001 — Gobierno de cambios y changelog

- **Estado:** accepted
- **Fecha:** 2026-08-05

## Contexto

Este repositorio gobierna estándares que se propagan a otros proyectos. Un
cambio pequeño aquí puede alterar muchos flujos de trabajo, por lo que la
historia debe ser legible y los cambios deben conservar un alcance revisable.

## Decisión

Todo cambio relevante debe actualizar `CHANGELOG.md` bajo `Unreleased`. Se
excluyen correcciones tipográficas sin efecto semántico y mantenimiento interno
que no altera estándares, perfiles, skills ni el bootstrap.

Cada unidad de cambio se clasifica antes de implementarse:

- **S — pequeño:** una intención, hasta 3 archivos y aproximadamente 100 líneas
  netas; sin cambio de contrato. Debe entregarse de forma independiente.
- **M — mediano:** una intención, entre 4 y 10 archivos o hasta unas 500 líneas
  netas; puede extender un contrato de forma compatible. Debe incluir
  verificación y documentación.
- **L — grande:** más de 10 archivos, más de 500 líneas, múltiples intenciones,
  migración o cambio incompatible. Debe dividirse en cambios S/M. Si no es
  posible, requiere un plan explícito y, cuando corresponda, otra decisión.

Los límites son señales para controlar alcance, no objetivos de productividad.
Un cambio conceptualmente complejo puede tratarse como L aunque tenga pocas
líneas.

Además:

1. Cada cambio tiene una sola intención observable.
2. Código, pruebas, documentación y changelog pertenecen a la misma unidad.
3. No se mezclan refactors no relacionados.
4. Los cambios incompatibles incrementan la versión mayor; las capacidades
   compatibles, la menor; las correcciones, el parche.
5. Una herramienta pasa de `proposed` a `adopted` mediante un cambio separado
   que documenta evidencia y límites.

## Alternativas consideradas

- **Confiar solo en commits:** no expresa impacto ni ofrece una vista curada.
- **Registrar absolutamente todo:** genera ruido y hace inútil el changelog.
- **Permitir cambios grandes sin umbrales:** reduce fricción inmediata pero
  dificulta revisión, reversión y atribución de efectos.

## Consecuencias

- Será posible reconstruir cuándo y por qué cambió el estándar.
- Los autores deberán mantener una entrada adicional por cambio relevante.
- Los cambios que superen los umbrales deberán dividirse o justificar su plan.
