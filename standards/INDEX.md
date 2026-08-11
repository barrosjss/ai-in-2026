# Catálogo de estándares

Cada entrada tiene una ficha con:

- estado: `proposed`, `adopted`, `deprecated` o `rejected`;
- tipo: `library`, `web-resource`, `cli`, `ide` u otro declarado en el dominio;
- nombre y URL o repositorio oficial;
- problema que resuelve;
- razón para adoptarla como estándar;
- límites y situaciones en las que no aplica;
- fecha de revisión.

Una librería es dependencia o código reutilizable. Una herramienta web de
recursos ayuda a obtener assets o datos de apoyo y no se instala en el
proyecto.

## Dominios

- [UI React](ui-react/INDEX.md) — librerías de interfaz
- [Web Performance](web-performance/INDEX.md) — APIs de plataforma y técnicas de velocidad
- [Backend](backend/)
- [Testing](testing/)
- [Tooling](tooling/INDEX.md) — CLI, IDE y herramientas web de recursos

## Regla de selección

Un estándar debe reducir decisiones repetidas, integrarse con el resto del
ecosistema y tener un coste de mantenimiento aceptable. Popularidad por sí sola
no es una razón de adopción.
