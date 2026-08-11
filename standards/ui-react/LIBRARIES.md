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

## Motion

- **Repositorio:** https://github.com/motiondivision/motion
- **Sirve para:** animaciones declarativas, gestos y transiciones en React.
- **Razón propuesta:** cubre interacciones complejas sin construir un motor de
  animación propio.
- **No usar cuando:** una transición CSS es suficiente; respetar siempre
  `prefers-reduced-motion`.

## Border Beam

- **Paquete:** `border-beam`
- **Documentación:** https://beam.jakubantalik.com/ (demo Pulse:
  https://beam.jakubantalik.com/pulse)
- **Repositorio:** https://github.com/Jakubantalik/border-beam
- **Sirve para:** envolver un componente con un borde o halo animado que lo
  resalte; el preset Pulse (`pulse-inner` / `pulse-outside`) da un resplandor
  respiratorio útil para indicar foco, actividad de un agente de IA o una UI
  más “viva”.
- **Razón propuesta:** comunica usabilidad de agentes y estados destacados sin
  reinventar el efecto; es ligero, no interfiere con pointer events y respeta
  `prefers-reduced-motion` en los modos Pulse.
- **No usar cuando:** el resalte se resuelve con un borde/anillo estático o CSS
  simple; cuando se aplica a demasiados elementos a la vez (pierde significado);
  o cuando Motion ya cubre una transición de entrada/salida más adecuada.

## Amicro

- **Paquete / CLI:** `@subhanhq/amicro`
- **Documentación:** https://amicro.vercel.app/
- **Repositorio:** https://github.com/Subhan-code/Amicro--Micro-transitions-
- **Alcance:** uso selectivo, no estándar de plataforma.
- **Sirve para:** incorporar de forma puntual componentes con microtransiciones
  e interacciones premium (botones, cards, loaders, etc.) cuando se quiere que
  algunos puntos de la UI se sientan más dinámicos o distintos del resto.
- **Razón propuesta:** aporta un catálogo listo de microinteracciones basadas en
  Motion/Tailwind sin obligar a rediseñar todo el sistema de componentes; el CLI
  permite copiar solo el componente necesario.
- **No usar cuando:** el componente base (shadcn/ui u otro estándar del proyecto)
  ya cubre el caso; cuando se necesite un look uniforme en toda la plataforma;
  o cuando se pretenda usarlo como librería general de UI. No instalar ni
  esparcir Amicro por defecto.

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
