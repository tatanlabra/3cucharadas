---
title: "Building a 95% CI longitudinal watch and zero-file in-memory DuckDB telemetry for local coding agents"
published: false
description: "Practical architecture and runnable v3.2 scripts: stat-revalidated Python caching, zero-dependency Rust scanning under rollback watch, fail-closed PostToolUse hooks, and sandboxed in-memory DuckDB."
tags: ai, rust, duckdb, productivity
canonical_url: https://3cucharadas.cl/en/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-v/
---

> **Local draft only** — do not publish until the canonical EN article is live on `3cucharadas.cl`.

When you run multiple local coding agents (Claude Code, Codex CLI, Gemini) under finite 5-hour and 7-day quotas, "self-improvement" quickly turns into Goodhart theater if you do not wire falsifiable gates. Auditing my own harness (`penta-agent`) exposed **483 identical patches emitted by an older lab (`Harness2`) with zero applied**.

Instead of writing another essay about agent memory, here are the four concrete engineering pieces I built—and packaged into the sanitized **`v3.2` public companion** ([`tatanlabra/penta-agent`](https://github.com/tatanlabra/penta-agent)) so you can run them locally in under 10 seconds with Python 3.11+ and no Qdrant or API keys.

### 1. Run the synthetic demo and stats verifier first

```bash
git clone https://github.com/tatanlabra/penta-agent.git
cd penta-agent
python3 examples/demo_parte_v.py
python3 examples/reproduce_part_v_stats.py
```

- `examples/demo_parte_v.py` exercises fail-closed hook redaction (`record_tool_telemetry.py`), zero-file in-memory DuckDB views (`query_telemetry.py`, gracefully skipped if `duckdb` is not installed), decoupled Layer 3 literal search (`session_recall_layer3.py`), and automatic `rollback_candidate` flagging (`autopoiesis_longitudinal.py`).
- `examples/reproduce_part_v_stats.py` recomputes the published **Run 3** idle 95% CIs, the `15/15` Wilson interval (`[0.7961, 1.0000]`), the two-sided exact sign test (`p = 0.00195` under H0), and the `rollback_candidate` verdict directly from `examples/part_v_published_metrics.json`.

### 2. Per-file `stat` revalidation over TTL caching

A cross-family audit by Claude caught a 1-second TTL blind window where a newly written secret in a monitored file could be served from cache. Adding per-file `stat` checks (`mtime`, size, inode) across all **573 monitored sources** eliminated the fixed 1-second TTL window between queries while keeping idle RAG row loading **11× faster** (`26.4 [26.2–26.8] ms → 2.4 [2.3–2.5] ms`, query-clustered 95% CI across `n=156` calls / `52` queries) and steady wall time down 25% (`90.3 [88.7–91.9] → 67.4 [64.2–70.5] ms`).

### 3. Treat Rust rewrites as reversible trials (`migrations-watch.json`)

Inspired by Hugging Face's `funes`, I wrote a zero-dependency Rust scanner (`tools/layer3-fastscan/`) over 7.64 GB of session transcripts (`10/10` exact parity with Python, `10/10` Rust wins, `p = 0.00195`). On a cold disk cache it hit **3.12× [2.64–3.78]**. On a warm OS page cache at true idle (`load 1.40–1.59`), Python dropped to `5.97 s` and Rust hit `2.79 s` (**1.92× [1.78–2.24]**, paired median saving `2.91 s`)—and `autopoiesis_longitudinal.py` automatically flagged it as `rollback_candidate` (`< 2.0×`). Disabling it takes one env var: `PENTA_LAYER3_RUST_BIN=off`.

### 4. Sandboxed in-memory DuckDB instead of a persistent `.duckdb` warehouse

Re-scanning 7.64 GB in Python to materialize a `.duckdb` file took `> 60 s` and risked stale drift. Instead, `scripts/query_telemetry.py` + `specs/telemetry-views.sql` project **183,157 rows** across 8 canonical JSONL/`.gz` logs into `:memory:` inside `LOCK_SH` in **3.3–3.8 s**, lock down DuckDB (`enable_external_access = false`, `lock_configuration = true`), and validate queries structurally via `extract_statements` (single `SELECT` only). Live `PostToolUse` events flow through `record_tool_telemetry.py` (100% stdlib, idle p95 `< 100 ms`, mode `0600`).

### Known boundaries (no shortcuts)

- Multi-month longitudinal series are not yet accumulated, and Loop 1 (`S14`) remains in its 30-day maturity window until January 4, 2027.
- Codex's live hook awaits its one-time `/hooks` trust approval, its isolated MCP bridge remains pending coverage, and Loop 2 (`CSI v2`) needs more real skills beyond `wallpaper-imagegen`.
- Across sequential hostile reviews by OpenAI Codex, Anthropic Claude, and Google Gemini Carbon, **68 P0/P1 code bugs** (plus 9 pre-code design P0s) were reproduced and fixed before tagging `v3.2`.

Read the full narrative, Maturana/Varela/Luhmann/Ashby framing, interactive light/dark figures, and references on [3 Cucharadas](https://3cucharadas.cl/en/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-v/).
