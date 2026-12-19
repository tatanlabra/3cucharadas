# Paquete NotebookLM · Cápsula de audio Parte V

Preparación y ensamblaje local del episodio conversacional de dos voces en **NotebookLM** para Spotify for Creators y Apple Podcasts (el sitio no aloja el binario desde el 2026-09-15; ver `docs/flujo-podcast.md`).

## Estado de piezas

| Pieza | Archivo | Estado |
|---|---|---|
| Fuente editorial limpia (oralidad) | `01-fuente.md` | Listo |
| Personalización Audio Overview | `personalizacion.txt` | Listo |
| Guion editorial de referencia (A/B) | `guion.md` | Listo |
| Registro de trazabilidad y hashes | `origen.yaml` | Actualizado v2 (`1115 s` · `18:35`, `-16,02 LUFS`, sin recorte) |
| Registro de evidencia y QA | `QA.md` | Pendiente cierre de escucha humana y URL Spotify |
| Máster sin tocar (fuera del repo) | `~/.local/state/3cucharadas/renders/vaciamiento-escolar-reconversion-cuidados/capsula-es-master-estereo.m4a` | Custodiado (`1093,78 s`) |
| Episodio con cortinas (subir a Spotify) | `/home/ende/Descargas/cortinas-preview/con_cortinas/Escuelas_con_menos_alumnos_y_la_brecha_de_cuidados_en_Chile.m4a` | Ensamblado v2 (`1115,28 s` · `18:35`, `-16,02 LUFS`, `-1,47 dBTP`, solo cortinas propias) |

## Descripción lista para pegar en Spotify for Creators

> **Título sugerido:** Escuelas con menos alumnos y cuidados en Chile: compartir antes que cerrar
>
> **Descripción:**
> ¿Qué pasa cuando en Chile la matrícula escolar cae en 74.816 estudiantes en un año y ya hay 88 personas mayores por cada 100 escolares? En este episodio recorro el cruce que hice entre registros del MINEDUC (2015–2026), recorridos por calles reales, el Mapa de Cuidados y la cartera de inversiones públicas al 30-11-2026 sobre 3.342 escuelas públicas. El hallazgo central es prudente: al filtrar el refuerzo docente (839 escuelas resguardadas), compartir el primer piso sin cerrar (67 de 154 prioridades) aparece como la salida más frecuente frente a cierres apresurados, mientras casi la mitad carece de centro de día cercano. Es un tamizaje descriptivo para priorizar visitas en terreno, nunca una orden de cierre.
>
> Cápsula generada con voces sintéticas (NotebookLM) a partir de la quinta parte de la serie sobre educación en Chile. Artículo completo, anexo metodológico, visor interactivo y datos abiertos en: https://3cucharadas.cl/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/
>
> 3 Cucharadas — Directo al grano.

## Cierre tras subir a Spotify for Creators

Una vez publicado en Spotify, pásame la URL `https://open.spotify.com/episode/<ID>` (sin `?si=`) para activar el bloque `audio:` + `ai_disclosure.components.audio: generated` en `_posts/2026-12-18-vaciamiento-escolar-reconversion-cuidados.md`, actualizar `origen.yaml` y `_data/distribucion.yml`, y correr los gates de `docs/flujo-podcast.md`.
