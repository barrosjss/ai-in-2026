# pnpm

- **Estado:** adopted
- **Tipo:** cli
- **URL:** https://pnpm.io/
- **Alcance:** requerido en todos los proyectos con `package.json`.
- **Revisión:** 2026-08-11

## Sirve para

Instalar y resolver dependencias de Node.js de forma determinista, con un
`node_modules` estricto y un almacén compartido en disco. Sustituye a `npm` y
`yarn` como gestor de paquetes único del proyecto.

## Razón adoptada

Dos motivos, en este orden:

**Seguridad de la cadena de suministro.**

- `node_modules` no es plano: cada paquete solo ve lo que declaró en sus
  dependencias. Elimina las *phantom dependencies*, es decir, importar un
  paquete que nunca declaraste y que desaparece cuando otra dependencia deja de
  arrastrarlo.
- Desde pnpm 10 los scripts de ciclo de vida (`postinstall` y similares) de las
  dependencias **no se ejecutan por defecto**. Hay que autorizarlos uno a uno en
  `onlyBuiltDependencies`. Ese es el vector habitual de los paquetes
  comprometidos, y aquí está cerrado salvo consentimiento explícito.
- `minimumReleaseAge` permite exigir que una versión lleve publicada un mínimo
  de tiempo antes de poder instalarse. La mayoría de publicaciones maliciosas se
  detectan y despublican en horas, así que esperar deja fuera esa ventana sin
  congelar versiones a mano.

**Sostenibilidad de versiones.**

- El campo `packageManager` en `package.json` fija la versión exacta del gestor,
  y Corepack la respeta. La misma versión de pnpm resuelve el árbol en la
  máquina del desarrollador y en CI.
- `pnpm-lock.yaml` es la fuente de verdad; `pnpm install --frozen-lockfile` es
  el modo por defecto en CI y falla si el lockfile no coincide con
  `package.json`, en vez de arreglarlo en silencio.
- En workspaces, el protocolo `catalog:` declara la versión de una dependencia
  una sola vez y todos los paquetes la referencian. Las actualizaciones dejan de
  ser un barrido paquete por paquete.
- El almacén direccionable por contenido guarda cada versión una vez en disco y
  la enlaza. Instalaciones más rápidas y repetibles, y menos peso en imágenes de
  contenedor.

## Cómo se aplica

- Un solo gestor por proyecto. Existe `pnpm-lock.yaml` y no existen
  `package-lock.json` ni `yarn.lock`.
- Fijar la versión: `corepack enable && corepack use pnpm@<versión>`, que
  escribe `packageManager` en `package.json`.
- Equivalencias frecuentes: `npm install` → `pnpm install`, `npm ci` →
  `pnpm install --frozen-lockfile`, `npm run x` → `pnpm x`, `npx x` →
  `pnpm dlx x`.
- Al añadir una dependencia que necesite compilarse (`esbuild`, `sharp`,
  binarios nativos), pnpm avisará de que su script quedó bloqueado. Autorizarla
  de forma explícita en `onlyBuiltDependencies`, nunca desactivar la protección
  de forma global.

## No usar cuando

- El proyecto no es de Node.js. Este estándar no aplica a repositorios Python,
  Go o similares.
- La plataforma de despliegue no soporta pnpm ni permite instalarlo. Verificar
  antes de empezar; hoy es raro, pero decide la viabilidad del proyecto.
- Un proyecto heredado con `package-lock.json` en producción: migrar es un
  cambio propio, con su verificación, no un efecto colateral de otra tarea.

## Límites

- Requiere pnpm disponible en la máquina y en CI. Un `npm install` accidental en
  un proyecto pnpm genera un lockfile paralelo y un árbol distinto; es el fallo
  más común y conviene bloquearlo en CI.
- Un puñado de herramientas antiguas asume `node_modules` plano y falla con
  enlaces simbólicos. La salida es `node-linker=hoisted` en `.npmrc`, que
  renuncia a la protección contra phantom dependencies: documentar el motivo si
  se llega a ese punto.
- `minimumReleaseAge` retrasa a propósito la adopción de versiones nuevas,
  incluidos los parches de seguridad urgentes. Para esos casos se salta la
  espera de forma puntual y consciente.

## Referencias

- Decisión: [`docs/decisions/0002-pnpm-como-gestor-de-paquetes.md`](../../docs/decisions/0002-pnpm-como-gestor-de-paquetes.md)
