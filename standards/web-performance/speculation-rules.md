# Speculation Rules API

- **Estado:** proposed
- **Tipo:** platform-api
- **URL:** https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API
- **Revisión:** 2026-08-11

## Sirve para

Indicarle al navegador, mediante un `<script type="speculationrules">` con JSON,
qué páginas debe **prefetch** (descargar el HTML) o **prerender** (cargar y
renderizar la página completa en segundo plano) antes de que el usuario haga
click. Al navegar, la página ya está lista y la transición es prácticamente
instantánea. Es estándar web: sin librerías, sin build, sin dependencias.

## Razón propuesta

Es la vía soportada por el navegador para conseguir navegación instantánea sin
adoptar un framework de SPA ni una librería de prefetch. Sustituye al obsoleto
`<link rel="prerender">`, que Chrome está retirando. En una web multipágina
convierte el LCP de la siguiente navegación en algo cercano a cero sin tocar la
arquitectura.

Permanece en `proposed` porque el beneficio depende del tipo de sitio y el coste
lo paga el usuario. Necesita medirse en un proyecto real antes de adoptarse.

## Soporte (verificado 2026-08-11)

| Navegador | Estado |
| --- | --- |
| Chrome / Edge | `prerender` desde 105; reglas de documento (`where`, `eagerness`) desde 121 |
| Safari | Implementado en 26.2, **desactivado por defecto** |
| Firefox | Sin soporte; posición favorable declarada solo para `prefetch` |

Los navegadores sin soporte ignoran el `<script>` en silencio. Es mejora
progresiva pura: no hay fallback que escribir ni riesgo de romper nada.

## Configuración de partida

El fragmento que circula en redes es un buen punto de partida pero está
incompleto. Esta es la versión corregida:

```html
<script type="speculationrules">
{
  "prerender": [{
    "where": {
      "and": [
        { "href_matches": "/*" },
        { "not": { "href_matches": "/logout*" } },
        { "not": { "href_matches": "/admin/*" } },
        { "not": { "href_matches": "/*\\?*(^|&)add-to-cart=*" } },
        { "not": { "selector_matches": "[rel~=nofollow]" } },
        { "not": { "selector_matches": "[download]" } },
        { "not": { "selector_matches": "[data-no-prerender]" } }
      ]
    },
    "eagerness": "moderate"
  }]
}
</script>
```

Qué cambia respecto al fragmento original:

- **Exclusión de URLs que mutan estado por GET.** `/logout` no es el único caso:
  `add-to-cart`, cambio de idioma, enlaces de un solo uso (OTP, confirmaciones)
  y cualquier endpoint que consuma cuota. Prerenderizar uno de esos ejecuta la
  acción sin que el usuario haya hecho click.
- **`/logout*` en vez de `/logout`.** El patrón exacto no cubre `/logout?next=/`.
- **`[download]`** — las descargas se posponen hasta la activación, así que
  prerenderizarlas solo desperdicia recursos.

`href_matches: "/*"` solo casa con el mismo origen, que es lo que mantiene la
regla razonablemente segura por defecto.

## El paso que casi nadie menciona: la analítica

Una página prerenderizada **ejecuta su JavaScript completo** antes de que el
usuario decida entrar. Sin protección, la analítica cuenta visitas que nunca
ocurrieron y los eventos se atribuyen mal. Instalar solo el `<script>` de arriba
y dejar Google Analytics tal cual corrompe los datos del sitio.

La corrección es diferir todo lo que tenga efecto observable:

```js
if (document.prerendering) {
  document.addEventListener("prerenderingchange", initAnalytics, { once: true });
} else {
  initAnalytics();
}
```

La misma regla aplica a A/B testing, banners de consentimiento, contadores de
vistas y cualquier `POST` que se dispare al cargar.

## Eagerness

| Valor | Se dispara cuando |
| --- | --- |
| `immediate` | Cuanto antes, sin esperar interacción |
| `eager` | A la mínima señal: el cursor se acerca al enlace |
| `moderate` | El puntero se mantiene sobre el enlace ~200 ms, o en `pointerdown` |
| `conservative` | Solo al empezar el click (`mousedown` / `pointerdown`) |

El valor por defecto es `conservative` para reglas de documento (`where`) e
`immediate` para listas de URLs (`urls`). El fragmento sube a `moderate` de
forma deliberada: es el punto de equilibrio recomendado.

Límites de concurrencia que aplica Chrome:

| Eagerness | Prefetch | Prerender |
| --- | --- | --- |
| `immediate` | 50 | 10 |
| `eager` / `moderate` / `conservative` | 2 (FIFO) | 2 (FIFO) |

Con `moderate` solo hay dos prerenders vivos a la vez; los nuevos desplazan a
los antiguos. Eso acota el coste por sí mismo.

## Control desde el servidor

- El navegador envía `Sec-Purpose: prefetch` o `Sec-Purpose: prefetch;prerender`.
  Sirve para excluir la petición de los logs de tráfico real o para rechazarla.
- Responder 204 o 205 impide el prerender pero permite el prefetch.
- `Clear-Site-Data: prefetchCache, prerenderCache` invalida especulaciones
  obsoletas cuando cambia el estado de sesión.
- Prerender cross-origin: prohibido entre sitios distintos. Entre subdominios
  del mismo sitio requiere que el destino envíe
  `Supports-Loading-Mode: credentialed-prerender`.

## No usar cuando

- El sitio tiene enlaces GET que mutan estado y no puedes enumerarlos con
  confianza. Empieza por `prefetch`, que no ejecuta JavaScript.
- No controlas la analítica ni los scripts de terceros de la página destino.
- El servidor no absorbe el tráfico extra: cada prerender es una petición real
  que puede no convertirse nunca en visita.
- El público objetivo usa mayoritariamente Safari o Firefox: hoy no obtiene
  beneficio, aunque tampoco perjuicio.
- Es una SPA donde la navegación ya es cliente-side. Aquí no aporta.

## Límites

- Los `<iframe>` cross-origin no cargan hasta la activación; los workers cargan
  pero no ejecutan. Un widget de terceros puede comportarse distinto de lo
  esperado.
- El `sessionStorage` se clona y la copia se descarta al activar.
- Gasta datos, CPU y batería del usuario en páginas que quizá nunca visite. En
  móvil con conexión medida es una decisión con consecuencias para él, no solo
  para tu métrica.
- Las Core Web Vitals mejoran de forma real pero también artificialmente: el LCP
  se mide desde la activación. Comparar antes y después exige tenerlo en cuenta.

## Seguimiento

`prerender_until_script` (origin trial desde enero de 2026, Chrome 144) es un
punto intermedio: descarga HTML y subrecursos y empieza a renderizar, pero
detiene la ejecución en el primer script bloqueante. Elimina buena parte del
problema de los efectos secundarios. Vale la pena reevaluar esta ficha cuando
salga del origin trial.

## Referencias

- https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API
- https://developer.chrome.com/docs/web-platform/prerender-pages
