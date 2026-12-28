# Medium Cross-Post Draft (EN) — Set Canonical URL on Import

**Canonical URL:** `https://3cucharadas.cl/en/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-v/`
**Status:** Local draft only — do not publish until canonical post is live.

## When your own agent monitor tells you to question your Rust rewrite

A few months ago I wrapped up the fourth article in my local multi-agent series believing I had solved a hard problem: how to make coding agents learn from their own failures without slowly decaying. I even leaned on Humberto Maturana, Francisco Varela, and Niklas Luhmann to call the loop *autopoiesis*.

Before publishing anything new on top of it, I froze every local log and ran an autopsy. What I found looked less like a self-improving organism and more like an "automatic" repair shop flashing green lights while the car kept rattling down the road: my earlier deterministic lab (`Harness2`) had emitted **483 identical patches in a row and applied zero**.

That surprise changed how I think about agent engineering. **Operational autopoiesis is never a shipped feature.** It is a continuous drift forced by a very mundane constraint: **finite usage quotas**—five-hour and seven-day windows across Anthropic, OpenAI, and Google. When you cannot burn unlimited tokens re-reading old transcripts or re-running the same failing tool calls, scarcity pushes you toward local zero-quota paths and honest measurement.

### Borrowing ideas without bolting on black boxes

Following Maturana and Varela's idea of *operational closure*, I stopped trying to bolt external memory frameworks on top of my setup. Instead, I dissected `funes` (33,849 lines of Rust), Mem0, Graphiti, and Letta/MemGPT and ported only the mechanisms that closed a proven gap under my own privacy and rollback rules.

The simplest change paid off immediately—after a scare. A pure-Python inverted-index cache over curated memory looked great until Claude spotted a 1-second TTL blind window where a newly written secret could still be served from stale memory. Adding per-file `stat` checks (`mtime`, size, inode) across all 573 monitored files eliminated that fixed 1-second TTL window between queries while keeping idle row loads **11× faster** (`26.4 → 2.4 ms`, query-clustered 95% CI over 156 calls / 52 queries) and steady wall time 25% lower (`90.3 [88.7–91.9] → 67.4 [64.2–70.5] ms`), with zero failures on our 47-query golden benchmark (`15/15` negative abstentions reported honestly with a 95% Wilson CI of `[0.80, 1.00]`).

### The day-one chart that did not survive warm disk cache

The harder lesson came from a zero-dependency Rust scanner (`layer3-fastscan`) I wrote to search 7.64 GB of raw session logs. On a cold disk cache, it looked like a clean win: **3.12× faster** (`95% CI [2.64, 3.78]`, `10/10` exact parity, `10/10` Rust wins, two-sided exact sign test `p = 0.00195` under H0).

Had I stopped there, I would have framed the chart and moved on. Instead, I wired every migration into a declarative longitudinal watch (`migrations-watch.json`). When we re-ran the exact same 10 paired queries at true idle on a warm OS page cache, Python dropped to `5.97 s` and Rust ran in `2.79 s`: **1.92× (`95% CI [1.78, 2.24]`)**. Because the point estimate dipped below the `2.0×` floor, my own monitor automatically flagged Rust as a **`rollback_candidate`**—not ordering an instant tear-out (the CI still straddles `2.0×`), but forcing structured biweekly review with a one-flag escape hatch (`PENTA_LAYER3_RUST_BIN=off`).

### Letting rival models break your assumptions

The same discipline saved me from building a stale `.duckdb` warehouse: measuring showed re-scanning 7.64 GB in Python blew past 60 seconds, so we switched to **sandboxed in-memory DuckDB** (`0` persistent `.duckdb` files, **183,157 canonical rows** queried in **3.3–3.8 s**, locked with `enable_external_access = false`). Passing the whole architecture through sequential hostile audits from three rival families—OpenAI Codex, Anthropic Claude, and Google Gemini Carbon—reproduced and closed **68 real P0/P1 code bugs** (plus 9 pre-code design P0s).

None of this claims victory: multi-month series are still building, my memory consolidation loop remains in its 30-day maturity gate through January 4, 2027, and Codex's live hook still awaits its one-time `/hooks` approval. What is ready today is a sanitized public companion ([`tatanlabra/penta-agent` `v3.2`](https://github.com/tatanlabra/penta-agent)) where anyone can run the synthetic demo and statistical checks locally in under 10 seconds—and decide for themselves whether their own agent loop is allowed to prove them wrong.

Read the full article with interactive light/dark figures, traceable memory diagram, and full references on [3 Cucharadas](https://3cucharadas.cl/en/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-v/).
