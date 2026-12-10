# Imágenes para generar con ChatGPT

Guarda cada imagen en esta carpeta (`charla-econova/img/`) con el nombre exacto. La presentación las carga solas; mientras falten, muestra la simulación dibujada.

Todo es para el mismo negocio: **Fruver del Centro**, un local de frutas y verduras en el Centro de Barranquilla.

## Demo 1 · El logo a la loca
Abre un chat nuevo en ChatGPT, sin contexto, y escribe literalmente esto. La gracia es que salga lo que salga.

| Archivo | Prompt |
|---|---|
| `logo-a-la-loca.png` | Hazme un logo para un fruver. |

## Demo 1 · Con bases
Corre de verdad los pasos 1 y 2 en Claude: los prompts están en la diapositiva "Brief, sistema, logo y aplicaciones" (botón Copiar). Mándame el **brief** y el **sistema** que te devuelva: reemplazo el texto de ejemplo por el real.

Después, en ChatGPT, pega el prompt en inglés que escribió Claude en el paso 2 y pide las versiones:

| Archivo | Qué pedir |
|---|---|
| `logo-principal.svg` ✅ | La versión principal del logo, fondo plano, formato cuadrado. |
| `logo-horizontal.svg` ✅ (derivado del SVG) | La versión horizontal, formato 16:9. |
| `logo-icono.svg` ✅ (derivado del SVG) | Solo el símbolo, para foto de perfil de redes, cuadrado. |
| `logo-una-tinta.svg` ✅ (derivado del SVG) | La versión a una sola tinta negra sobre blanco. |

Luego, en el mismo chat, con el logo elegido:

| Archivo | Prompt |
|---|---|
| `post-instagram.jpg` ✅ | Post cuadrado de Instagram para Fruver del Centro con la oferta "Mango de azúcar, hoy a $2.500". Usa exactamente el logo, los colores y las tipografías del sistema. |
| `bolsa.jpg` ✅ | Foto de producto de una bolsa de papel kraft con el logo de Fruver del Centro impreso, sobre un mostrador de madera. Formato 4:3. |
| `letrero.jpg` ✅ | Fachada de un local pequeño de frutas en el Centro de Barranquilla con el letrero de Fruver del Centro, colores del sistema, luz de mañana. Formato 4:3. |
| `delantal.jpg` ✅ | Foto de un delantal de trabajo con el logo de Fruver del Centro bordado, colgado en un gancho, fondo neutro. Formato 4:3. |

## El caso · La bodega
Estas son fotos realistas. Pídelas en un chat aparte.

| Archivo | Prompt |
|---|---|
| ✅ `bodega-antes.jpg` | Foto realista, como tomada con celular, de la bodega de un fruver pequeño en el Centro de Barranquilla, Colombia. Canastillas plásticas de colores apiladas sin orden, mangos, aguacates, papayas y bananos mezclados, algunas frutas pasadas de maduras atrás, cajas de cartón en el piso, luz de bombillo, pared con pintura gastada. Sin personas, sin texto. Formato 3:2. |
| ✅ `bodega-despues.jpg` | Foto realista de la misma bodega pequeña, ahora organizada: estantes metálicos marcados con letras grandes A, B y C, cada canastilla en su puesto con una etiqueta blanca pegada al frente, lo que llegó primero adelante, piso limpio, una nevera vertical al lado. Sin personas. Formato 3:2. |
| ✅ `etiqueta-lote.jpg` | Primer plano realista de una canastilla plástica con mangos de azúcar y una etiqueta blanca escrita a mano con marcador negro que dice: "L-101 · Mango · Llegó 6 dic · Vence 11 dic · A1". Formato 4:3. |

## Opcional · La app hecha en Lovable
Si quieres mostrar que la app se generó de verdad: pega el prompt "Con bases" de la diapositiva "Hazme una app contra un encargo claro" en Lovable y guarda una captura como `app-lovable.png`.
