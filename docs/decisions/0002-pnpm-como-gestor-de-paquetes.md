# 0002 — pnpm como gestor de paquetes en todos los proyectos Node

- **Estado:** accepted
- **Fecha:** 2026-08-11

## Contexto

Cada proyecto nuevo obliga a elegir gestor de paquetes, y esa elección arrastra
el lockfile, la forma del `node_modules`, los comandos de CI, las imágenes de
contenedor y la documentación. Decidirlo proyecto por proyecto produce un
parque heterogéneo donde cada repositorio se instala distinto.

El gestor de paquetes es además el punto por donde entra código de terceros al
proyecto. Un `postinstall` de una dependencia transitiva se ejecuta con los
permisos del desarrollador o del runner de CI, antes de que nadie haya revisado
nada. Los incidentes conocidos de la cadena de suministro en npm han seguido ese
camino: publicar una versión comprometida de un paquete popular y esperar a que
las instalaciones automáticas la propaguen en cuestión de horas.

## Decisión

Todo proyecto con `package.json` usa **pnpm** como único gestor de paquetes, con
la versión fijada mediante `packageManager` y Corepack.

La ficha [`standards/tooling/pnpm.md`](../../standards/tooling/pnpm.md) queda en
estado `adopted` desde su creación, y se declara en `bootstrap/required.json`
para que acompañe a todo perfil materializado.

Los dos motivos que sostienen la decisión:

1. **Seguridad.** El `node_modules` estricto impide depender de paquetes no
   declarados; el bloqueo de scripts de ciclo de vida por defecto cierra el
   vector de ataque habitual; `minimumReleaseAge` añade una cuarentena temporal
   frente a versiones recién publicadas.
2. **Sostenibilidad de versiones.** `packageManager` fija el gestor,
   `pnpm-lock.yaml` con `--frozen-lockfile` fija el árbol, y el protocolo
   `catalog:` fija una sola versión por dependencia en workspaces.

Ninguno de los dos es una preferencia de velocidad. El ahorro de disco y de
tiempo de instalación es una consecuencia agradable, no la razón.

## Alternativas consideradas

- **npm.** Es el que viene con Node y no exige instalar nada. Pero su
  `node_modules` plano permite importar dependencias transitivas sin declararlas,
  lo que produce roturas al actualizar cualquier dependencia intermedia, y
  ejecuta los scripts de instalación por defecto. Sin ventaja de seguridad
  frente a pnpm, y la que aportaba —estar preinstalado— la neutraliza Corepack.
- **Yarn.** Yarn Classic está en mantenimiento. Yarn Berry con Plug'n'Play
  resuelve los mismos problemas de estricticidad, pero rompe compatibilidad con
  herramientas que esperan `node_modules` en disco y exige un `nodeLinker`
  alternativo en muchos casos. Más fricción por el mismo resultado.
- **Bun.** Instala más rápido y trae runtime y test runner integrados. Su
  semántica de instalación y su compatibilidad con el ecosistema todavía se
  mueven demasiado para apoyar en ella todos los proyectos futuros. Vale la pena
  reevaluarlo como candidato más adelante; no como estándar hoy.
- **No decidir y elegir por proyecto.** Reduce fricción en el primer día y la
  multiplica después: cada repositorio con su propio arranque, su propio CI y su
  propia sorpresa.

## Consecuencias

- pnpm debe estar disponible en cada máquina y en cada pipeline de CI. Corepack
  cubre el caso normal; las imágenes de contenedor necesitan habilitarlo de
  forma explícita.
- Las dependencias que requieren compilación deben autorizarse una a una en
  `onlyBuiltDependencies`. Es trabajo manual la primera vez que aparece cada
  paquete, y es exactamente el punto de la protección.
- Los comandos de la documentación y de los scripts dejan de ser `npm`/`npx`.
- Los proyectos existentes con `package-lock.json` no quedan en falta de forma
  automática: migrarlos es un cambio con su propio alcance y verificación.
- Elegir otro gestor en un proyecto concreto pasa a requerir una decisión que
  reemplace a esta, no una preferencia del momento.

## Referencias

- [`standards/tooling/pnpm.md`](../../standards/tooling/pnpm.md)
- [`0001-change-governance.md`](0001-change-governance.md)
- https://pnpm.io/
