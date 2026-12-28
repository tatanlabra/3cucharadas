# This Week in Rust — Propuesta local (envío tras publicación canónica)

- **Sección sugerida:** `Observations/Thoughts` (o `Project Updates`)
- **Título sugerido:** *Why my own 95% CI longitudinal monitor flagged a zero-dependency Rust log scanner for rollback (3.12x cold disk vs. 1.92x warm idle)*
- **URL del artículo (solo enviar tras deploy canónico):** https://3cucharadas.cl/en/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-v/
- **Repositorio público (`v3.2`, Rust scanner en `tools/layer3-fastscan/`):** https://github.com/tatanlabra/penta-agent/tree/v3.2/tools/layer3-fastscan

## Resumen de envío (2–3 líneas neutras para PR en `rust-lang/this-week-in-rust`)

A transparent benchmark note on writing a zero-dependency Rust scanner (`layer3-fastscan`, custom RFC 8259 JSON parser) to search 7.64 GB of local coding-agent transcripts with 10/10 exact parity against Python (`10/10` Rust wins, two-sided exact sign test `p = 0.00195` under H0). While cold-disk runs hit `3.12x` (`95% CI [2.64, 3.78]`), warm-cache idle reruns dropped to `1.92x` (`95% CI [1.78, 2.24]`, paired median saving `2.91 s`), causing the project's own longitudinal 95% CI watch to automatically flag it as a `rollback_candidate` for structured biweekly review. Includes a `< 10 s` reproducible companion (`v3.2`).
