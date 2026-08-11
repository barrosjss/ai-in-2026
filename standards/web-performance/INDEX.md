# Web Performance

Técnicas y APIs de plataforma que afectan la velocidad percibida de una web.
A diferencia de `tooling/`, lo que se documenta aquí **sí corre en el navegador
del usuario** y consume sus recursos, así que cada entrada debe declarar su
coste, no solo su beneficio.

## Tipos

| Tipo | Descripción |
| --- | --- |
| `platform-api` | Capacidad estándar del navegador, sin dependencias |
| `technique` | Convención o patrón de implementación |
| `library` | Código reutilizable que se instala en el proyecto |

## Candidatos

| Área | Entrada | Referencia | Tipo | Estado |
| --- | --- | --- | --- | --- |
| Navegación instantánea | [Speculation Rules](speculation-rules.md) | https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API | platform-api | proposed |

## Criterios de evaluación

- Mejora una métrica observable, no una sensación. Declarar cuál.
- El coste recae de forma explícita: ancho de banda, CPU o batería del usuario,
  o carga en el servidor.
- Degrada sin romper en navegadores que no lo soportan.
- No distorsiona la analítica ni las métricas del propio proyecto.
- Preferir capacidades de plataforma sobre librerías cuando cubran el caso.
