# Reddit r/LocalLLaMA — Propuesta local

> **Regla dura antes de abrir el formulario:** leer y pegar aquí las reglas vigentes de `https://old.reddit.com/r/LocalLLaMA/about/rules` en sesión humana antes de ejecutar `scripts/reddit_prefill_urls.py`. Sin reglas leídas no se abre el envío.

**Título:** I added 95% CI longitudinal monitoring to my local multi-agent harness—and it immediately flagged my own Rust migration for rollback

**Cuerpo:**
A few months ago I posted about trying to build a self-improving local coding-agent setup (`penta-agent`, running Qdrant + append-only JSONL + Ollama locally alongside Claude Code, Codex CLI, and Gemini).

When I audited the real logs recently, my earlier deterministic lab (Harness2) had produced **483 identical patches and applied zero**. That forced a rethink: self-improvement is not a one-time feature, it is an ongoing process driven by **finite cross-provider quotas** and verified by **permanent measurement with 95% confidence intervals**.

Three concrete lessons from the rebuild:
1. **Zero-token Layer 1 cache with per-file `stat` revalidation:** After Claude caught a 1-second TTL secret-leak blind window, I added per-source `stat` checks (`mtime`, size, inode) across all 573 monitored files, eliminating the fixed TTL window between queries. At idle (`156` calls across `52` queries, query-clustered 95% CI), row loading dropped from **26.4 [26.2–26.8] ms to 2.4 [2.3–2.5] ms (11×)** and steady wall time dropped from **90.3 [88.7–91.9] to 67.4 [64.2–70.5] ms**, with 0 `gold v5` failures (`15/15` negative abstentions reported with a 95% Wilson CI of `[0.80, 1.00]`).
2. **Migrations are trials, not trophies:** Inspired by Hugging Face's `funes`, I built a zero-dependency Rust scanner (`layer3-fastscan`) across 7.64 GB of session logs (`10/10` exact parity, `10/10` Rust wins, two-sided exact sign test `p = 0.00195` under H0). On a cold disk cache it hit **3.12× [2.64–3.78]**. On a warm OS page cache at true idle (`load 1.40–1.59`), Python dropped to `5.97 s` and Rust hit `2.79 s`: **1.92× [1.78–2.24]**—and my own `migrations-watch.json` monitor flagged it as `rollback_candidate` (`< 2.0×`, one-flag revert via `PENTA_LAYER3_RUST_BIN=off`).
3. **Three rival model families auditing the same harness + zero-file DuckDB:** Across sequential reviews (covering the core loops, the 95% CI monitor, and sandboxed in-memory DuckDB querying `183,157` JSONL/`.gz` rows in `3.3–3.8 s` with zero `.duckdb` files), OpenAI Codex, Anthropic Claude, and Google Gemini Carbon caught **68 real P0/P1 code bugs** (plus 9 pre-code P0 design catches).

I packaged the sanitized runnable modules into `tatanlabra/penta-agent` (`v3.2`, https://github.com/tatanlabra/penta-agent) so anyone can run `python3 examples/demo_parte_v.py` (`< 10 s`, no Qdrant or API keys) and `python3 examples/reproduce_part_v_stats.py` to check the math directly.

Full write-up with charts and explicit limits (once live): https://3cucharadas.cl/en/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-v/
