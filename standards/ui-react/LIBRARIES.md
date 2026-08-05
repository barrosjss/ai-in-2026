# Fichas de librerías UI React

Revisión inicial: 2026-08-05. Estado común: `proposed`.

## shadcn/ui

- **Repositorio:** https://github.com/shadcn-ui/ui
- **Sirve para:** incorporar componentes accesibles y editables directamente en
  el código del proyecto.
- **Razón propuesta:** evita depender de una caja negra y permite que el diseño
  evolucione sin una capa rígida de personalización.
- **No usar cuando:** el proyecto necesita una librería empaquetada con soporte
  centralizado y actualizaciones automáticas.

## Radix UI Primitives

- **Repositorio:** https://github.com/radix-ui/primitives
- **Sirve para:** resolver interacción, foco, teclado y ARIA en componentes sin
  imponer estilos visuales.
- **Razón propuesta:** separa accesibilidad y comportamiento de la presentación.
- **No usar cuando:** una primitiva nativa de HTML resuelve correctamente el
  caso o shadcn/ui ya encapsula la primitiva necesaria.

## Tailwind CSS

- **Repositorio:** https://github.com/tailwindlabs/tailwindcss
- **Sirve para:** componer estilos mediante utilidades y tokens compartidos.
- **Razón propuesta:** mantiene juntas estructura y presentación, y reduce CSS
  ad hoc cuando existe una disciplina de diseño.
- **No usar cuando:** el equipo o producto ya tiene otro sistema de estilos
  consolidado; no mezclar paradigmas sin una migración explícita.

## Lucide

- **Repositorio:** https://github.com/lucide-icons/lucide
- **Sirve para:** ofrecer iconos SVG consistentes mediante componentes React.
- **Razón propuesta:** API simple, estilo visual coherente y carga por icono.
- **No usar cuando:** la marca exige un set propio o el icono comunica mejor con
  texto visible.

## Motion

- **Repositorio:** https://github.com/motiondivision/motion
- **Sirve para:** animaciones declarativas, gestos y transiciones en React.
- **Razón propuesta:** cubre interacciones complejas sin construir un motor de
  animación propio.
- **No usar cuando:** una transición CSS es suficiente; respetar siempre
  `prefers-reduced-motion`.

## React Hook Form

- **Repositorio:** https://github.com/react-hook-form/react-hook-form
- **Sirve para:** administrar estado, validación y envío de formularios React.
- **Razón propuesta:** reduce renders y funciona bien con componentes no
  controlados y validadores externos.
- **No usar cuando:** el formulario es tan pequeño que el estado nativo resulta
  más claro.

## Zod

- **Repositorio:** https://github.com/colinhacks/zod
- **Sirve para:** definir esquemas y validar datos en tiempo de ejecución con
  inferencia de tipos TypeScript.
- **Razón propuesta:** permite compartir el contrato entre límites de entrada,
  formularios y lógica de aplicación.
- **No usar cuando:** otro validador ya es parte del framework o el contrato se
  genera desde una fuente externa.
