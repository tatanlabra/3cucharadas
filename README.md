# ¡Hola! Soy Cristián Labra Olivares (tatan)

Economista y servidor público desde 2012, con un fuerte interés en el uso de datos, estadística y programación para la formulación de políticas sociales. Mi objetivo es plasmar por acá mis intereses y colaborar.

### Sobre este espacio

Este lugar nace de la necesidad de **compartir, aprender y colaborar**. Aquí encontrarás contenido sobre:

-   Políticas sociales y diseño basado en evidencia.
-   Visualización de datos y programación aplicada.
-   Ética pública, software libre y cooperación.

### Herramientas

Trabajo principalmente con **Stata**, **R**, **Python**, **SQL**, **Julia** y sistemas **Linux**.

### Contacto

Si quieres comentar, criticar o colaborar, puedes encontrarme en:

-   **Email:** [tatanlabra@gmail.com](mailto:tatanlabra@gmail.com)
-   **X (Twitter):** [@tatanlabra](https://x.com/tatanlabra)
-   **Mastodon:** [@asiole@mastodon.social](https://mastodon.social/@asiole)
-   **Bluesky:** [@labra.bsky.social](https://bsky.app/profile/labra.bsky.social)

---

**Gracias por pasar por aquí** 🙌

## Publicación

Sitio publicado en: https://3cucharadas.cl/

Este repositorio se publica productivamente mediante GitLab Pages. GitHub se
conserva como espejo público, respaldo y redirector de la URL histórica
`https://tatanlabra.github.io/3cucharadas/`, no como hosting productivo del
contenido principal.

La carpeta `difusion/` es solo local: no se versiona en este repositorio público.

Para revisar mensajes de difusión antes de publicarlos, ejecutar
`scripts/difusion-review-url.sh`. El comando levanta o reutiliza el visor local,
detecta el último borrador disponible en `difusion/state/drafts` e imprime una
URL validada. También acepta un ref explícito, por ejemplo:
`scripts/difusion-review-url.sh multiagente-penta-agent-memoria`.

Para regenerar un carrusel PDF de LinkedIn desde un HTML local, ejecutar
`scripts/render-linkedin-carousel.sh difusion/linkedin/<ref>-carrusel.html`.
El script cuenta las láminas, renderiza cada slide en 1080x1350 con Firefox
headless y produce el PDF junto con un preview mosaico.

## Operación RSS diaria (server-side)

- El widget RSS se genera durante el build de GitLab CI: `.gitlab-ci.yml`
  ejecuta `scripts/fetch_news.py` antes de `jekyll build`.
- GitHub Pages no publica una copia del sitio real; solo sirve redirectores
  estáticos desde la rama `gh-pages-redirect`.
- No hay commits automáticos diarios de `_data/feedly_news.json`; el JSON es artefacto de build.

### Configuración requerida en GitLab UI

1. Ir a `Build > Pipeline schedules` en el proyecto `tatanlabra/3cucharadas`.
2. Crear schedule diario con cron: `0 9 * * *` (UTC).
3. Seleccionar branch objetivo: `main`.
4. Guardar y ejecutar una corrida manual inicial para validar que el job `build_site` publique el widget actualizado.
