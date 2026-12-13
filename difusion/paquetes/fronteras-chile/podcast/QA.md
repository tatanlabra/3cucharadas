# QA · Cápsula de audio NotebookLM (`fronteras-chile`)

## Verificación de preparación editorial (ejecutada el 2026-12-13)
- [x] Post canónico leído íntegramente (`_posts/2026-12-13-fronteras-chile.md`).
- [x] `01-fuente.md` limpio de front matter, Liquid, HTML y sintaxis de tablas sin perder cifras ni límites.
- [x] `personalizacion.txt` sin marcadores genéricos, con formato Deep Dive, longitud media, 2 voces (A es-ES / B es-CL), advertencia sobre acentos y límite descriptivo explícito.
- [x] `guion.md` con registro ligero de evidencia `EV-01`..`EV-14` fuera del texto hablado y atribución al artículo («el artículo midió»).
- [x] Cifras clave revisadas contra el post canónico (6.862 UV, 16.126.873 hab. RSH, 28,7 % Shorrocks, 0,74 → 0,13 / -82,7 %, +0,64 multivariado, 2,62x / 1,86x, 62,7 % intracomunal, 67,8 % → 41,8 %, percentil 55 regional, 27,0 / 35,0 MAUP, +13,6 / +10,8 La Florida–La Pintana, +10,2 / +9,3 La Serena–Coquimbo).

## Paso manual pendiente (autor en https://notebook.google.com/)
- [ ] Crear cuaderno aislado para `fronteras-chile` y cargar **solo** `01-fuente.md`.
- [ ] Elegir Audio Overview → **Análisis en profundidad (Deep Dive)** → longitud **media** (ni Shorter ni Longer) → español → 2 presentadores.
- [ ] Pegar literalmente `personalizacion.txt` y generar audio.
- [ ] Descargar máster en `${XDG_STATE_HOME:-$HOME/.local/state}/3cucharadas/renders/fronteras-chile/`.

## Escucha humana y verificación técnica (pendiente tras generación)
- [ ] Medir duración real con `ffprobe` (ventana objetivo `600–1800 s`; si excede, documentar antes de cortar).
- [ ] Escucha humana completa: continuidad, pronunciación de siglas (SIVUST, IGVUST, BIDAT, RSH, FCM, AVPP, MAUP, SKATER), ausencia de alucinaciones o lectura de instrucciones.
- [ ] Comprobar si los dos acentos (A es-ES / B es-CL) salieron realmente distintos y registrarlo en `origen.yaml`.
- [ ] Re-encodear a mono 64k `.mp4` (`assets/audio/fronteras-chile/capsula-es-<duracion>s.mp4`), registrar en `docs/contracts/repo-governance.yaml` (`owned_large_files`), añadir `audio:` + `ai_disclosure.components.audio: generated` al front matter (sin declarar en `_data/visuales/`), y verificar `HTTP 206` con `Range: bytes=0-99` tras deploy.
