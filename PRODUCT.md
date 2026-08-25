# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- **Visitantes / clientes potenciales** (público del sitio en `/` y `/menu`): personas en Garzón, Huila (y alrededores) decidiendo dónde comer o qué pedir, mayoritariamente desde el celular. Su trabajo: conocer el restaurante, ver el menú con precios y fotos, y pasar a pedir por WhatsApp o visitar el local.
- **Administrador del restaurante** (`/admin`, panel autenticado con Flask-Login): el dueño u operador que mantiene el menú al día — agrega/edita/elimina platos y categorías, marca disponibilidad, y actualiza datos de contacto y logo. Entra con menor frecuencia que los visitantes y probablemente desde un dispositivo distinto (posiblemente también móvil).

## Product Purpose

Sitio web de "La Carreta Food", restaurante especializado en carne de búfalo en Garzón, Huila. Existe para mostrar el menú del restaurante y convertir visitantes en pedidos vía WhatsApp o visitas al local. Incluye un panel administrativo simple para que el dueño gestione el menú sin tocar código. Éxito = un visitante entiende la oferta, encuentra el plato que quiere, y hace clic en "Pedir" (WhatsApp) o visita el restaurante.

## Positioning

100% carne de búfalo — no es una hamburguesería genérica de res. El sitio comunica un diferenciador de salud/calidad explícito frente a la carne de res tradicional (copy actual en `index.html`): 55% menos calorías, 11% más proteína, 70% más minerales. Orgullo huilense / identidad regional ("Sabor que nos mueve").

## Operating Context

- No hay carrito ni pago en línea: el flujo de pedido es "ver menú → clic en WhatsApp con mensaje prellenado con el nombre del plato". El pedido real se cierra por chat.
- El menú se organiza por categorías (`Categoria` → `Plato`), con orden configurable y disponibilidad on/off por plato.
- El dueño sube imágenes de platos y logo directamente desde el panel (Cloudinary como almacenamiento).
- Desplegado en Render, con PostgreSQL en producción y SQLite en desarrollo local.
- Mucho tráfico esperado desde móvil (clientes consultando el menú en el celular antes o durante la decisión de pedir).

## Capabilities and Constraints

- Stack existente: Flask + Jinja2 (server-rendered), CSS y JS vanilla (sin framework de frontend ni build step), SQLAlchemy + PostgreSQL/SQLite.
- Autenticación simple de un solo admin (Flask-Login, un usuario `admin`).
- Sin buscador ni paginación en el menú; todas las categorías/platos se listan en una sola página con filtro por categoría en JS (mostrar/ocultar secciones).
- Sin sistema de pedidos/pagos in-app; todo pedido se redirige a WhatsApp.
- Imágenes de platos e info del restaurante son editables por el admin — el diseño no debe asumir contenido fijo (nombres largos, sin imagen, sin descripción, etc. son casos reales, no hipotéticos).

## Brand Commitments

- Nombre: "La Carreta Food". Eslogan: "Sabor que nos mueve".
- Paleta actual: rojo, negro, blanco (con amarillo como acento ya presente en el CSS). El usuario confirmó rojo/negro/blanco como paleta de marca a mantener.
- Tipografías actuales: Oswald (títulos) + Open Sans (cuerpo), vía Google Fonts.
- Ubicación: Cra 6 No 3-05 B/El Progreso, Garzón, Huila. Redes: Instagram y Facebook @lacarretafoodgarzon.

## Evidence on Hand

- Copy real de beneficios nutricionales de la carne de búfalo ya está en `templates/index.html` (sección "Nosotros") — no inventar cifras nuevas.
- Fotos del local y del logo existen en `Informacion e imagenes/` y `static/images/` (varias fotos de WhatsApp sin curar/optimizar).
- Hay un PDF de carta de menú (`Informacion e imagenes/carta menu LA CARRETA 2026.pdf`) que puede servir de referencia de contenido del menú real.
- No hay testimonios, reseñas ni prensa documentados — no fabricar.

## Product Principles

1. El menú es el corazón del producto: la jerarquía visual, la carga de página y el flujo de decisión deben priorizar que el visitante encuentre y entienda los platos rápido.
2. Mobile-first de verdad: la mayoría de clientes reales llegan desde el celular; cualquier decisión de layout, tipografía o touch target se valida primero en viewport móvil.
3. El camino a "Pedir por WhatsApp" debe ser corto y obvio en cada pantalla relevante (hero, cada plato, contacto) — es la única conversión que existe.
4. El panel admin es una herramienta operativa para una sola persona no técnica: prioriza claridad y prevención de errores (confirmaciones, estados legibles) sobre densidad de información.
5. Preservar identidad de marca ya validada (rojo/negro/blanco, Oswald/Open Sans, "Sabor que nos mueve") — el trabajo de diseño es refinamiento, no reinvención de la marca.

## Accessibility & Inclusion

No se estableció un estándar formal. Dado el público general local (incluyendo posibles usuarios mayores o con conexiones/datos móviles limitados), mantener buen contraste, tamaños de texto legibles y peso de página razonable.
