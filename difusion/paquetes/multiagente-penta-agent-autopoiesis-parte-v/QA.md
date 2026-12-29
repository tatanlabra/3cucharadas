# QA del paquete de difusión — Parte V (actualizado 2026-12-29)

- [x] Canónico publicado y verificado en vivo en `3cucharadas.cl` (ES y EN `HTTP 200`, `10/10` assets y `feed-dev-en.xml`, pipeline GitLab CI `#516` `success`).
- [x] Companion público `tatanlabra/penta-agent` `v3.2` publicado y verificado en vivo (`7/7` `HTTP 200`, commit `612bc89`).
- [x] DEV.to ya tiene borrador remoto creado automáticamente (`devto_article_id: 5398930`, registrado en `_data/distribucion.yml`) — no crear duplicado; solo revisar y publicar manualmente.
- [x] Ningún canal social/externo fue publicado automáticamente; respuesta EN escueta para LinkedIn (`https://lnkd.in/p/dk3j7n-z`) agregada en `linkedin.md` y validada con `verify_difusion_coherente.rb`.
- [x] Carrusel PDF editorial 4:5 de 5 láminas generado en disco (`linkedin/out/carrusel-linkedin.pdf`, `passed: true`, 5 pesos `FiraSans` embebidos, enlace UTM clickeable, 24 citas verificadas contra `_posts/` y PDF, inspección visual 5/5 en `linkedin/out/visual-review.json`, desrastreado de Git por `repo-governance.yaml`).
- [x] `linkedin.md` en español de Chile consistente (`una caché`, primera persona + tuteo sobrio), adjuntando el carrusel PDF 4:5 y con enlaces directos en el cuerpo (sin «truco del primer comentario»).
- [x] Regla de no duplicación cumplida: `medium.md` (narrativo), `devto.md` (operativo con comandos `v3.2`) y `01-en-source.md` (fuente estructurada) son textos distintos; `hn.txt` incluye 3 objeciones técnicas preparadas; `twir.md` listo para *This Week in Rust*.
- [x] Sin mencionar literalmente "ELI5" ni incluir secretos/rutas privadas (`scan_secret_literals.py` OK).
- [x] Respuesta EN escueta en hilo propio de LinkedIn (`https://lnkd.in/p/dk3j7n-z`) publicada (**declarado por el autor** el 2026-12-29) y registrada en `_data/distribucion.yml`.
- [x] Borrador bilingüe Mastodon + Bluesky validado con dry-run limpio (`post_push_difusion.sh`) y programado para `2026-12-29 07:44:00 -03` mediante `difusion-autopoiesis-parte-v-0744.timer` (sin marcar como `publicado` antes de su ejecución y verificación vía API pública).
- [x] Kit remoto iOS enviado por Telegram (carrusel PDF 4:5, copy LinkedIn ES limpio, título/URL/comentario autor de HN).
- [ ] Pendiente (humano): revisar/publicar borrador remoto DEV.to `#5398930`, subir post nativo LinkedIn ES con `carrusel-linkedin.pdf` y enviar enlace + comentario inicial en Hacker News.
- [ ] Pendiente (automático 07:44 -03): ejecución en vivo de `difusion-autopoiesis-parte-v-0744.timer` con reconciliación automática en `_data/distribucion.yml` y acuse por Telegram.
- [ ] Pendiente (Reddit): leer y pegar reglas vigentes de `https://old.reddit.com/r/LocalLLaMA/about/rules` en sesión humana antes de abrir `reddit_prefill_urls.py`.
