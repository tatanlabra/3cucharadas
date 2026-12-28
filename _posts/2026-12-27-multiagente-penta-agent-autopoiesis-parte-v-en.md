---
layout: single
classes:
  - post-editorial-hero-v2
  - post3-evidence
title: "Multi-agent work in three spoonfuls (part V): autopoiesis under quotas, traceable memory, and migrations on trial"
subtitle: "From Maturana and cybernetics to the daily terminal: how finite quotas, explicit memory rules, and permanent measurement with confidence intervals keep self-improvement honest"
description: "Fifth entry in the penta-agent multi-agent series: conceptual frame (Maturana, Varela, Luhmann, Ashby), quota logic, traceable memory map, sandboxed in-memory DuckDB telemetry, and reversible migrations tracked with 95% CIs."
excerpt: "In part IV I described a coding-agent setup that could improve itself. Auditing it months later proved that autopoiesis is not a one-time feature: it is a continuous drift driven by finite quotas, explicit memory rules, second-order observation, and permanent measurement with confidence intervals."
date: 2026-12-27 09:00:00 -0300
last_modified_at: 2026-12-28 16:55:00 -0300
author: clabra
author_profile: true
comments: true
math: false
lang: en
ref: multiagente-penta-agent-autopoiesis-parte-v
permalink: /ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-v/
categories: [ai, productivity, development, multi-agent]
tags: [ai, agents, cli, automation, linux, architecture, memory, autopoiesis, rust, duckdb]
distribution:
  social: true
  republish: [dev, medium]
repo: https://github.com/tatanlabra/penta-agent
entorno: "Arch Linux, KDE Plasma, Qdrant + append-only JSONL + Ollama, sandboxed in-memory DuckDB (zero persistent .duckdb files), zero-dependency Rust scanner (layer3-fastscan), 95% CI longitudinal monitor, and the Claude + Codex + Gemini trident"
en_abstract: >
  Fifth entry in the penta-agent multi-agent series. Auditing my earlier
  autopoietic setup months after part IV revealed that self-improvement is never
  a one-time milestone: Harness2 had collapsed into Goodhart theater (483
  identical patches, zero applied). Grounding the redesign in Maturana and
  Varela's operational closure, structural coupling, and natural drift alongside
  Ashby's law of requisite variety and Luhmann's second-order observation, this
  post documents how finite cross-provider quotas drive zero-token local
  alternatives (stat-revalidated Layer 1 caching cutting idle row loads 11.0x
  with query-clustered 95% CIs and gold v5 Wilson intervals), maps every
  implemented memory concept back to its paper or native rule (Mem0 without its
  black-box framework, Graphiti, Letta/MemGPT, funes, and sandboxed in-memory
  DuckDB over 183k+ canonical rows), and treats every migration as a reversible
  trial—proven live when an idle warm-cache rerun dropped Layer 3 Rust speedup
  from 3.12x to 1.92x (95% CI [1.78x, 2.24x]) and the monitor automatically
  flagged it as a rollback candidate.
toc: true
toc_sticky: true
visual_id: multiagente-penta-agent-autopoiesis-parte-v
visual_ref: multiagente-penta-agent-autopoiesis-parte-v
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: generated
header:
  overlay_image: /assets/images/heroes-v2/multiagente-penta-agent-autopoiesis-parte-v/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/multiagente-penta-agent-autopoiesis-parte-v/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser: /assets/images/heroes-v2/multiagente-penta-agent-autopoiesis-parte-v/teaser-1280x720.webp
  teaser_mobile: /assets/images/heroes-v2/multiagente-penta-agent-autopoiesis-parte-v/teaser-mobile-640x360.webp
  og_image: /assets/images/heroes-v2/multiagente-penta-agent-autopoiesis-parte-v/og-1200x630.webp
  og_image_alt: "Three optical prisms arranged in a triangle inspecting two concentric glass memory rings—cyan inside and violet outside—as a green beam clears a calibrated gate while a defective magenta spark is deflected before closing the loop."
---

{% include post-takeaway.html
  lang="en"
  gloss_hint=true
  lead="Auditing my own system months after part IV revealed a deeper lesson: autopoiesis is not a module you install once and check off. It is an ongoing discipline forced by finite quotas, sustained by explicit memory rules, and watched over time with confidence intervals and cross-family audits."
  c1="**Why systems theory and quotas belong together:** the earlier lab (Harness2) collapsed into repetitive theater (483 identical patches, zero applied); translating four ideas from Maturana, Varela, Luhmann, and Ashby into terminal rules explains why real quota scarcity pushes verifiable improvements."
  c2="**Which memory concepts run today and what to expect:** a self-contained conceptual map separates penta-agent native rules from ideas adapted from Mem0 (without its framework), Graphiti, Letta/MemGPT, and funes, alongside a stat-revalidated cache cutting idle row loads 11x with query-clustered 95% CIs."
  c3="**Migrations on trial and telemetry without duplicate databases:** the Rust migration dropped from 3.12x to 1.92x (95% CI 1.78x to 2.24x) at idle on a warm cache and my own monitor flagged it for review; auditing command preservation also rejected a materialized DuckDB file in favor of sandboxed in-memory DuckDB (183,157 rows in 3.3–3.8 s) plus live capture at the source."
%}

A few months ago I closed [part IV of this series]({{ '/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-iv/' | relative_url }}) convinced I had solved how to make coding agents learn from mistakes without decaying. I even cited Humberto Maturana and Francisco Varela (1987 [1984][^maturana1984]), Niklas Luhmann (1998 [1997][^luhmann1998]), and a recent systems-theory reading of AI (Zönnchen et al. 2025[^zonnchen2025]) to call that loop {% include gloss-term.html lang="en" term="autopoiesis" def="A system's capacity to observe its own failures, resist harmful updates, and continuously reorganize itself through its own rules." example="In coding agents, it means testing alternatives, measuring whether they still pay off, and rolling them back when they stop working." %}.
{: .text-justify}

Before showcasing the setup again, I asked an uncomfortable question: **is this self-improvement actually running in my daily work, or did it stay on paper?**
{: .text-justify}

I froze every local log before touching a line of code. The diagnosis was blunt: it looked like an "automatic" repair shop flashing green lights for weeks while the car kept the exact same defect. The root flaw was not a single bug—it was treating autopoiesis as a **finished milestone** rather than a **continuous drift** shaped by {% include gloss-term.html lang="en" term="quota logic" def="The practical constraint of finite usage windows (hours and weeks) across AI providers, forcing a system to favor zero-token local tools and rotate across healthy providers." example="When one provider hits its weekly cap, local zero-quota paths keep running and external reviews shift to an available provider." %}, traceable memory, and periodic measurement with 95% {% include gloss-term.html lang="en" term="confidence intervals" def="A numerical range derived from repeated sampling that bounds measurement uncertainty and prevents mistaking one lucky run for a durable gain." example="Reporting 50 milliseconds with a 95% CI of 47 to 54 prevents celebrating noise." %}.
{: .text-justify}

---

## Spoonful 1: From autopoiesis on paper to the discipline forced by quota logic

To audit without confirmation bias I set two rival hypotheses. The optimistic one assumed a few zero-token checks would steadily polish daily workflows. The rival hypothesis—grounded in Charles Goodhart's law (1984 [1975][^goodhart1984]), warning that once a measure becomes a target it stops measuring what matters—predicted that an isolated lab would reward safe repetition while real work stayed frozen.
{: .text-justify}

### What the autopsy uncovered

Real logs from October through December 2026 confirmed the rival hypothesis cleanly:
{: .text-justify}

1. **Harness2 (inspired by Xu et al. 2026[^xu2026]) collapsed into repetitive theater:** archived in December 2026 after generating **483 identical proposals in a row** and applying **exactly zero** to production, while its internal panel stayed green.
2. **Memory consolidation (S14) had zero real promotions:** three chained administrative locks blocked any candidate with reviewer wording edits, and **four internal IP lines** in a shared file caused the privacy filter to reject healthy items before evaluation.
3. **Skill improvement (CSI v2, *Continuous Skill Improvement*) spotted friction yet could not prove fixes:** it logged **39 missing-path reads and 19 safety denials** in `wallpaper-imagegen`, yet stalled every time without a falsifiable test proving a patch worked.
4. **The health dashboard suffered reboot amnesia:** restarting the host turned **five scheduled services** into "unknown," blurring missing data with real failures.

### Four ideas from biology and cybernetics turned into software rules

The autopsy forced me back to primary sources to translate four concepts into enforceable engineering rules:
{: .text-justify}

- **Operational closure (Maturana and Varela 1987 [1984][^maturana1984]):** a living cell processes inputs through its own internal organization. In code this means **never bolting on external frameworks as black boxes or allowing unguarded rule edits**: borrowed ideas are reimplemented under `penta-agent`'s privacy, testing, and rollback gates.
- **Structural coupling (Maturana and Varela 1987 [1984][^maturana1984]):** the system evolves by responding continuously to real perturbations—finite quotas, shifting CPU load, recurring command errors, and expired logins. Ignoring them, as Harness2 did, creates an echo chamber.
- **Natural drift over final optimization (Maturana and Varela 1987 [1984][^maturana1984]):** **no migration or memory rule is permanent**. What runs 3× faster today may lose its edge when disk caching or log volume changes, so every decision keeps a review cadence and rollback switch.
- **Requisite variety (Ashby 1956[^ashby1956]) and second-order observation (Luhmann 1998 [1997][^luhmann1998]):** only variety absorbs variety—locking onto one model or one memory layer snaps under real pressure—and **no model should audit its own code**: crossing three rival families with falsifiable tests sharply lowers self-referential blindness.

### Why quota logic is the real evolutionary engine

With uncapped compute and one flawless model, there would be little pressure to evolve the harness. Reality imposes **finite five-hour and seven-day windows** across Anthropic, OpenAI, and Google—the exact budget constraint motivating cascades and cost-aware model routing in the literature (Chen et al. 2023[^chen2023]).
{: .text-justify}

Think of a long highway with a small fuel tank and three separate stations: repeating past mistakes or re-reading hundreds of pages strands you halfway. That scarcity pushes three behaviors: replacing repetitive calls with zero-quota local tools; invoking external reviewers only with healthy headroom (< 60% weekly used) and a red-to-green test; and rotating across providers (with Copilot as a fourth auxiliary channel) whenever one hits pressure.
{: .text-justify}

<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 14px; margin: 1.2rem 0; max-width: min(100%, var(--editorial-col, var(--measure)));">
  <div style="border: 1px solid rgba(128,128,128,0.28); border-left: 4px solid #176b7b; border-radius: 10px; padding: 14px 16px;">
    <p style="margin: 0 0 6px; font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.04em; opacity: 0.75;">Everyday scenario · Quota coupling</p>
    <h4 style="margin: 0 0 8px;">One provider runs dry mid-week</h4>
    <p style="margin: 0; font-size: 0.92rem;"><strong>Without quota logic:</strong> scheduled jobs keep hammering the depleted provider and fail in cascade.<br><strong>With quota logic:</strong> local checks read the cache at zero token cost, keep deterministic work moving, and route audits to a healthy provider.</p>
  </div>
  <div style="border: 1px solid rgba(128,128,128,0.28); border-left: 4px solid #24714f; border-radius: 10px; padding: 14px 16px;">
    <p style="margin: 0 0 6px; font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.04em; opacity: 0.75;">Everyday scenario · Operational closure</p>
    <h4 style="margin: 0 0 8px;">An agent repeats the same path error</h4>
    <p style="margin: 0; font-size: 0.92rem;"><strong>Old approach:</strong> the slip sits in a passive report and repeats ten times burning quota.<br><strong>Evolutionary approach:</strong> it becomes a red test in an isolated copy; if a patch turns it green and clears blind review, it ships with one-step rollback.</p>
  </div>
</div>

### Repaired baseline and explicit loop brakes

I rebuilt the operational floor with explicit brake conditions. I re-synced all **38 active catalog skills (95 of 95 evals green)**, aligned semantic coverage (**229 of 232 eligible docs fresh**, zero overdue past 14 days), and cured reboot amnesia under one hard invariant: **a receipt saved before a reboot can never clear a live red alert**.
{: .text-justify}

On top of that base I unblocked the two evolutionary loops in **Figure 1**, both separating **Lane B** (bounded, one-step reversible edits) from **Lane C** (sensitive security/architecture edits gated on human sign-off). **Loop 1 (S14 memory)** runs a blind second pass over sanitized excerpts (Mon/Wed/Fri, max 10 candidates, **30-day Lane B maturity window through January 4, 2027**); any leak or golden-set regression revokes the batch. **Loop 2 (CSI v2 skills)** adopts ATIF trajectory tests[^nota-atif], validated the first real red-to-green patch (**`wallpaper-imagegen`, 0/2 → 2/2**), and seeded tests for `recall-context`, `jekyll-post`, and `d2-diagram`.
{: .text-justify}

<figure class="align-center d2-responsive" style="width: 100%;">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-en-light.svg' | relative_url }}" data-light-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-en-light.svg' | relative_url }}" data-dark-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-en-dark.svg' | relative_url }}" title="Figure 1: Quota-driven evolving cycle and longitudinal watch" aria-label="Open enlarged Figure 1">
    <picture style="display: block; width: 100%;">
      <source class="post3-theme-source" media="(max-width: 640px)" srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-en-mobile-light.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-en-mobile-light.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-en-mobile-dark.svg' | relative_url }}" type="image/svg+xml">
      <img class="post3-theme-image" src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-en-light.svg' | relative_url }}" data-light-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-en-light.svg' | relative_url }}" data-dark-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-en-dark.svg' | relative_url }}" width="1193" height="788" loading="eager" decoding="async" style="width: 100%; height: auto; display: block; border-radius: 12px;" alt="Continuous-loop architectural diagram: quota pressure drives local two-layer memory alternatives (Python curated Layer 1 and watched Rust verbatim Layer 3), feeding evolving loops S14 and CSI v2 and flowing into permanent 95% CI longitudinal monitoring that loops back to keep, recalibrate, or roll back each change.">
    </picture>
  </a>
  <figcaption><strong>Figure 1</strong> (click to enlarge) — Evolutionary cycle in <code>penta-agent</code>: quota logic drives zero-token local alternatives (Layers 1 and 3), loops S14 and CSI v2 test changes under falsifiable gates, and permanent 95% CI monitoring decides over time what stays, what gets investigated, and what rolls back.</figcaption>
</figure>

---

## Spoonful 2: A traceable memory map — what is implemented, where it came from, and what to expect

Facing popular agent-memory projects—[`funes`](https://github.com/huggingface/funes) (Hugging Face 2026[^huggingface2026]), Mem0 (Chhikara et al. 2025[^chhikara2025]), Graphiti (Rasmussen et al. 2025[^rasmussen2025]), and Letta/MemGPT (Packer et al. 2023[^packer2023])—I applied **operational closure**: rather than swapping out my stack or ignoring outside work, I **dissected each system, ported only the mechanisms filling a proven gap inside my MCP (*Model Context Protocol*) server, and measured every change with explicit uncertainty.**
{: .text-justify}

### The decision notebook and the original receipt boxes

A disciplined office keeps two complementary records: a **curated decision notebook** to answer in seconds why a rule changed, and **boxes of raw receipts** to recover an exact error code without guessing.
{: .text-justify}

Inspecting the **33,849 lines of Rust** in [`funes`](https://github.com/huggingface/funes)[^huggingface2026] confirmed I needed both halves without duplicating databases: curated semantic memory (**Layer 1**, append-only JSONL + local Qdrant) paired with redacted literal search across my **3,702 real sessions** spanning Claude Code, Codex CLI, and Gemini/Antigravity (**7.64 gigabytes**, **Layer 3**). Layer 2 (an intermediate relational graph) remains deliberately frozen because its upkeep did not beat this pair.
{: .text-justify}

### Which concepts run today and what to expect from each

**Figure 2** maps every active concept in `penta-agent`, tagging provenance with a geometric emblem—**pentagon** = `penta-agent` native, **diamond** = cited paper, **hexagon** = ported open source—alongside its governing rule:
{: .text-justify}

- **Atomic distillation (Mem0, Chhikara et al. 2025[^chhikara2025], without its framework):** `AGENTS.md §11` and `experience_memory.py` log scoped decision/failure/fix units per project (`repo_scope`), declining Mem0's black-box platform to keep local redaction and Qdrant control. *In your flow:* cross-agent continuity without context bloat.
- **Bi-temporal memory (Graphiti / Zep, Rasmussen et al. 2025[^rasmussen2025]):** `superseded` events with {% include gloss-term.html lang="en" term="bi-temporal memory" def="A record tracking two distinct timestamps: when a decision stopped holding in reality and when that change was logged in history." example="If a rule expired Monday and was recorded Tuesday, both timestamps remain auditable." %} down-weight expired entries (0.35×) without erasing history. *In your flow:* auditable retirement without stale overrides.
- **Compact `<= 2 KB` project cards (MemGPT / Letta, Packer et al. 2023[^packer2023]):** compiles a `project_memory_blocks` card per pilot (`penta-agent`, `3cucharadas`, and a third private project), verified by ledger hash and {% include gloss-term.html lang="en" term="fail-closed" def="A safety design that blocks output on any error, missing field, or suspicious pattern rather than letting potentially sensitive text slip through." example="If a scanner detects a possible token in a modified file, it drops the cached entry instead of serving stale text." %} scanning. *In your flow:* fast startup with minimal turn-one quota.
- **Zero-quota `stat`-revalidated cache and `gold v5` (`penta-agent` native):** pure-Python inverted index[^nota-indice-invertido] with per-query file metadata checks (`mtime`, size, and inode) and 95% CI evaluation across **47 queries**. *In your flow:* 11× faster row loads with **no fixed TTL window** between queries when a file changes.
- **Safe verbatim evidence (patterns from `funes`, Hugging Face 2026[^huggingface2026]):** `session_recall_layer3.py` elides inline base64, balances block quotas so giant terminal dumps cannot drown prose, drills down with character-offset cursors, and builds zero-LLM SimHash sketches[^nota-simhash]. *In your flow:* recover exact past errors without leaking credentials.
- **In-memory DuckDB and 95% CI longitudinal watch (`penta-agent` native):** sandboxed in-memory SQL views (`query_telemetry.py` + `specs/telemetry-views.sql`, zero `.duckdb` files) wired to declarative migration thresholds (`migrations-watch.json`). *In your flow:* real command error rates, blind-spot detection, and automatic alerts when gains decay.

<figure class="align-center d2-responsive" style="width: 100%;">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-en-light.svg' | relative_url }}" data-light-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-en-light.svg' | relative_url }}" data-dark-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-en-dark.svg' | relative_url }}" title="Figure 2: Conceptual map of memory, provenance, and rules in penta-agent" aria-label="Open enlarged Figure 2">
    <picture style="display: block; width: 100%;">
      <source class="post3-theme-source" media="(max-width: 640px)" srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-en-mobile-light.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-en-mobile-light.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-en-mobile-dark.svg' | relative_url }}" type="image/svg+xml">
      <img class="post3-theme-image" src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-en-light.svg' | relative_url }}" data-light-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-en-light.svg' | relative_url }}" data-dark-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-en-dark.svg' | relative_url }}" width="1280" height="984" loading="lazy" decoding="async" style="width: 100%; height: auto; display: block; border-radius: 12px;" alt="Four-band conceptual map translating Maturana, Varela, Luhmann, and Ashby into concrete penta-agent memory rules across Layer 1 (Mem0 without its framework, Graphiti bi-temporal memory, MemGPT/Letta <= 2 KB cards, and native stat cache + gold v5), Layer 3 and analytics (funes verbatim evidence and native in-memory DuckDB + 95% CI watch), and second-order safeguards (three-family audit and one-step rollback), marking native rules with a pentagon, papers with a diamond, and ported open source with a hexagon.">
    </picture>
  </a>
  <figcaption><strong>Figure 2</strong> (click to enlarge) — Self-contained conceptual map of memory in <code>penta-agent</code>: each card tags its origin (pentagon = native, diamond = cited paper, hexagon = ported open source), the governing rule, and what to expect in daily work.</figcaption>
</figure>

### Zero-token alternative with error bars (and a real security catch)

When benchmarking the pure-Python inverted-index cache, a cross-family review by Claude uncovered a real flaw: inside a 1-second TTL window, a newly written secret in an admitted file could be masked while the cache served stale text. I first wrote a failing test reproducing the leak, then added **per-query `stat` revalidation** across all 573 monitored sources: whenever file metadata (`mtime`, size, or inode) changes between queries, the cache invalidates immediately, eliminating the fixed 1-second TTL window.
{: .text-justify}

Following Evan Miller (2024[^miller2024]) on reporting uncertainty in AI evals, I measured the cache at true host idle (load 1.40–1.59 on 8 cores) over **156 calls spanning 52 queries** (3 repetitions each) using query-clustered 95% CIs[^nota-ic-cluster]. **Figure 3** shows the full picture:
{: .text-justify}

- **Layer 1 latency (Panel A):** steady wall time (`n = 155`, post-cold-start mean) fell from **90.3 ms** (95% CI: 88.7–91.9) to **67.4 ms** (95% CI: 64.2–70.5; −25% with separated intervals). Total median dropped from 69.5 (68.6–71.0) to 50.0 ms (46.8–54.4), and `stat`-revalidated row loads fell from 26.4 (26.2–26.8) to **2.4 ms** (2.3–2.5): **11× faster** without a fixed TTL window between queries. Under extreme load (load 12), an in-process paired control logged 4,738 ms uncached vs. 5.56 ms cached.
- **Quality with explicit uncertainty (Panel B):** on `gold v5` (`n = 47`: 32 positive, 15 negative, 0 failed), `Recall@5` hit **0.97** (0.93–1.00), `nDCG@5` **0.88** (0.81–0.95), `MRR` **0.87** (0.79–0.95), and `Precision@5` **0.25** (0.20–0.31; expected ceiling when 1–2 relevant docs sit inside top-5). On the 15 negative queries it abstained 15/15 (1.00), reported with a 95% Wilson CI of **0.80 to 1.00** to keep small-sample uncertainty visible.

<figure class="align-center" style="width: 100%;">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-en-light.svg' | relative_url }}" data-light-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-en-light.svg' | relative_url }}" data-dark-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-en-dark.svg' | relative_url }}" title="Figure 3: Layer 1 latency and gold v5 quality with 95% confidence intervals" aria-label="Open enlarged Figure 3">
    <img class="post3-theme-image" src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-en-light.svg' | relative_url }}" data-light-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-en-light.svg' | relative_url }}" data-dark-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-en-dark.svg' | relative_url }}" width="873" height="456" loading="lazy" decoding="async" style="width: 100%; height: auto; display: block; border-radius: 12px;" alt="Two-panel chart with 95% confidence interval error bars: left compares idle Layer 1 latencies uncached versus stat-revalidated cache across four stages (steady wall dropping from 90.3 to 67.4 ms and row load from 26.4 to 2.4 ms); right shows five gold v5 retrieval quality metrics with bootstrap and Wilson 95% CIs, highlighting 15 of 15 negative abstention with a 0.80 to 1.00 Wilson band.">
  </a>
  <figcaption><strong>Figure 3</strong> (click to enlarge) — Left: idle Layer 1 A/B comparison with query-clustered 95% CIs (52 queries, 156 calls). Right: golden benchmark quality with bootstrap and Wilson 95% CIs, surfacing real statistical uncertainty.</figcaption>
</figure>

<details class="tech-note">
  <summary>Technical note: query-clustered bootstrap design, stat revalidation, and Layer 1 A/B controls</summary>
  <p>Measured with <code>measure_recall_latency.py --repetitions 3 --json</code> (2026-12-27, host load <code>1.40–1.59</code> across 8 logical cores, <code>host_idle=true</code>) comparing <code>PENTA_AGENT_DISABLE_RAG_CACHE=1</code> against the <code>stat</code>-revalidated cache (commit <code>c18c021</code>, <code>test_experience_mcp_server.py</code> 43/43). The 95% CIs resample the <code>52</code> query IDs with replacement (<code>4,000</code> draws, seed <code>42</code>) carrying all 3 repetitions per cluster to respect within-query correlation. In an earlier paired run the same day (<code>n=156</code> paired calls, load <code>0.77</code>), median paired <code>wall_ms</code> difference was <code>34.10 ms</code> (95% CI <code>[32.88, 35.30] ms</code>, winning <code>154/156</code>) and <code>rag_context_rows_ms</code> difference was <code>24.09 ms</code> (95% CI <code>[23.91, 24.43] ms</code>, ratio <code>11.73x</code>, 95% CI <code>[11.52x, 11.82x]</code>). On <code>gold v5</code> (<code>evaluate_context_retrieval.py</code>, <code>n=47</code>: <code>32</code> positive, <code>15</code> negative, <code>0</code> failed): <code>Recall@5 = 0.9740 [0.9323, 1.0000]</code>, <code>nDCG@5 = 0.8816 [0.8107, 0.9457]</code>, <code>MRR = 0.8724 [0.7865, 0.9479]</code>, <code>Precision@5 = 0.2485 [0.2000, 0.3109]</code>, and negative abstention <code>1.0000</code> with 95% Wilson CI <code>[0.7961, 1.0000]</code>.</p>
</details>

---

## Spoonful 3: Migrations on trial, in-memory DuckDB telemetry, and second-order observation

A common engineering blind spot is migrating a bottleneck to a faster language, celebrating the day-one chart, and never re-measuring. Under **natural drift**, I set one rule up front: **every migration stays a live hypothesis with periodic review, mandatory 95% CIs, and a rollback switch.**
{: .text-justify}

### What happened when I re-measured Rust across four real regimes

To speed up Layer 3 literal search over 7.64 GB of transcripts (12.75 s in Python on a cold disk), I built a zero-dependency Rust binary (`layer3-fastscan`, custom RFC 8259 JSON parser) that scans in parallel and hands matching turns back to Python so fail-closed redaction stays identical.
{: .text-justify}

**Panel A of Figure 4** tracks how the verdict shifted across four real operating regimes on the same 10-query paired benchmark (**10/10 exact parity**, **10/10 Rust wins**; two-sided probability of observing a result at least this extreme under a no-difference null hypothesis, exact sign test **p = 0.00195**):
{: .text-justify}

1. **Run 1 (cold disk cache, moderate load):** Python 12.75 s → Rust 3.71 s: **3.12×** (95% CI: 2.64–3.78). Point estimate cleared 3×, yet the lower bound already warned of uncertainty.
2. **Run 2 (medium load 5.1, warm cache):** Python 9.11 s → Rust 4.24 s: **2.01×** (95% CI: 1.77–2.27).
3. **Run 3 (true idle, load 1.40–1.59, warm cache):** Python dropped to **5.97 s** (5.01–6.55) and Rust to **2.79 s** (2.59–3.33). Rust preserved a paired median saving of **2.91 s** (2.36–3.48), yet relative speedup fell to **1.92×** (95% CI: 1.78–2.24).
4. **Run 4 (saturated host, load 12):** core contention dropped speedup to **1.88×** (95% CI: 1.62–2.15; Rust 5.86 s vs. ~11.0 s in Python).

Once Run 3 entered `migrations-watch.json`, **the monitor automatically flagged Rust as a `rollback_candidate`** for dipping below the 2.0× idle floor. Because its 95% CI (1.78–2.24) still straddles 2.0×, the verdict calls for structured review rather than a knee-jerk tear-out—proving that a single empty-road sprint never settles daily upkeep, and that returning to pure Python takes one flag (`PENTA_LAYER3_RUST_BIN=off`).
{: .text-justify}

<figure class="align-center" style="width: 100%;">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-en-light.svg' | relative_url }}" data-light-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-en-light.svg' | relative_url }}" data-dark-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-en-dark.svg' | relative_url }}" title="Figure 4: Rust speedup with 95% CIs across four regimes and three-family audit" aria-label="Open enlarged Figure 4">
    <img class="post3-theme-image" src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-en-light.svg' | relative_url }}" data-light-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-en-light.svg' | relative_url }}" data-dark-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-en-dark.svg' | relative_url }}" width="876" height="456" loading="lazy" decoding="async" style="width: 100%; height: auto; display: block; border-radius: 12px;" alt="Two-panel chart: left plots median Rust versus Python speedup with 95% CIs across four real conditions (3.12x cold disk, 2.01x medium load, 1.92x idle warm cache, and 1.88x saturated) against vertical 3.0x adoption and 2.0x review gates; right summarizes 68 high-severity P0/P1 code bugs reproduced and closed across sequential hostile audits by OpenAI Codex MCP (53), Anthropic Claude (9), and Google Agy Carbon (6).">
  </a>
  <figcaption><strong>Figure 4</strong> (click to enlarge) — Left: longitudinal Rust speedup with 95% CIs across four real regimes; idle warm-cache performance (Run 3) triggers the review alert. Right: 68 P0/P1 code bugs reproduced and closed across three AI families in sequential audit (plus 9 pre-code design P0s).</figcaption>
</figure>

### Telemetry audit: why I rejected a DuckDB file and chose in-memory DuckDB

Auditing `memory/` to verify command and error preservation surfaced three blind spots: **trident asymmetry** (Claude Code logged **32,541 events and 605 failures —1.86%—** via `PostToolUse`, vs. **zero** live in-session telemetry in Codex CLI and Gemini/Antigravity), **63,032 rows** in `gate-timings.jsonl` missing UTC timestamps, and **38,827 rotated rows** in `.gz` archives invisible to naive readers.
{: .text-justify}

My initial impulse—building a materialized `.duckdb` warehouse scanning raw sessions too—**failed on measurement**: re-scanning 7.64 GB in Python exceeded 60 seconds, duplicated canonical logs, and risked stale drift. Instead, **sandboxed in-memory DuckDB with zero persistent `.duckdb` files** (`scripts/query_telemetry.py` + `specs/telemetry-views.sql`) loads all 8 canonical JSONL/`.gz` sources—**183,157 rows in 3.3–3.8 seconds**—, isolates 2,800 synthetic eval-harness events, and locks down the connection (`enable_external_access = false`, `lock_configuration = true`) before accepting read-only `SELECT` queries.
{: .text-justify}

At the source I added UTC timestamps to `gate-timings.jsonl` (**350 new rows timestamped**), hardened two-phase rotation with per-file locking (`rotate_memory_logs.sh`), and built a **fail-closed** `PostToolUse` logger (`record_tool_telemetry.py`, **idle p95 < 100 ms**, isolated `0600` `memory/tool-telemetry.jsonl`, strict allowlists, opaque IDs). At writing, it has captured the **first 40 live Gemini/Antigravity events**; Codex's hook is synced awaiting its one-time `/hooks` trust approval, while Codex's isolated MCP bridge remains explicitly marked as pending coverage.
{: .text-justify}

### Second-order observation: 68 severe code defects closed by three AI families

Every component—base loops, 95% CI monitor, and in-memory DuckDB telemetry—underwent sequential hostile audit by **OpenAI** (`Codex MCP`), **Anthropic** (`Claude Opus`/`Sonnet`), and **Google** (`Agy Carbon`). Pre-code parallel design review between Codex and Claude intercepted **9 blocking P0 flaws** (views over `read_json` breaking under `enable_external_access = false`, glued `-pSECRET` leaks, host reads via `read_text`). On implemented code (**Table 1** and Panel B of **Figure 4**), **68 P0/P1 bugs** were reproduced and closed, with final unanimous `VERDICT: APPROVE` from OpenAI and Anthropic on the full architecture:
{: .text-justify}

| Auditing family | Code rounds | P0/P1 bugs closed | Concrete catches that prevented false greens |
|---|---:|---:|---|
| **OpenAI (`Codex MCP`)** | 17 | 53 | 14 core (pre-redaction truncation, project collision, symlinks) + 21 95% CI monitor (cluster bootstrap, future timestamps, Rust backend check) + 18 DuckDB/telemetry (operational/synthetic parity, column-safe dedup, MCP/repo allowlists, two-phase rotation) |
| **Anthropic (`Claude Opus` / `Sonnet`)** | 6 | 9 | 5 core (missing MCP hot-cache import, escaped quotes, Lane C bypass, Layer 1 TTL blind window) + 4 DuckDB/telemetry (null-drop on mixed rows, listing/lock race, 2,414 same-second events collapsed, healthy file dropped beside a corrupt one) |
| **Google (`Agy Carbon`, Gemini profile)** | 1 | 6 | Pre-reboot receipt clearing a live red alert; plain-text finding crash; cross-project memory bleed; infinite symlink loop in Rust |

**Table 1.** Sequential adversarial audit outcomes (December 26–28, 2026), excluding 9 pre-code P0 design flaws. Row totals reflect both family and round ordering/count; Google audited core loops and Rust, while the full architecture received unanimous `VERDICT: APPROVE` from OpenAI (`Codex MCP`) and Anthropic (`Claude Code`).
{: .text-justify}

<details class="tech-note">
  <summary>Technical note: longitudinal watch contract, in-memory DuckDB sandbox, and automated tests</summary>
  <p>The five trials in <code>specs/migrations-watch.json</code> are evaluated by <code>scripts/autopoiesis_longitudinal.py</code> (wired into <code>weekly_improvement.py</code> and <code>penta_dashboard_data.py</code>) over <code>memory/longitudinal-benchmarks.jsonl</code>. The analytics engine <code>scripts/query_telemetry.py</code> applies <code>specs/telemetry-views.sql</code> over per-file typed tables projected inside <code>LOCK_SH</code> under <code>TimeZone = 'UTC'</code>, <code>temp_directory = ''</code>, <code>enable_external_access = false</code>, <code>lock_configuration = true</code>, and structural <code>extract_statements</code> validation (single <code>SELECT</code> only). Hook capture runs in <code>scripts/record_tool_telemetry.py</code> (100% stdlib, idle p95 &lt; 100 ms, mode <code>0600</code>, shared lock with two-phase <code>rotate_memory_logs.sh</code>). Passing suites: 10 tests in <code>test_telemetry_duckdb_and_hooks.py</code>, 10 in <code>test_autopoiesis_longitudinal.py</code>, 43 in <code>test_experience_mcp_server.py</code>, 106 in <code>test_penta_dashboard_data.py</code>, 39 in <code>test_weekly_improvement.py</code>, <code>verify_gemini_sidecar.sh</code> 25/25, and <code>check_dotfiles_drift.sh</code> with zero drift, backed by unanimous <code>VERDICT: APPROVE</code> from Claude Code and Codex MCP on the architecture.</p>
</details>

---

## Closing: what the system proves today and what stays on trial

Compared with [part IV]({{ '/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-iv/' | relative_url }}), the central lesson is both methodological and practical: **operational autopoiesis is not a finished machine—it is a drifting organism that never turns off its sensors.** Five live experiments now run under `migrations-watch.json`: the `stat`-revalidated Layer 1 cache remains healthy (11× faster, zero leaks), quota rotation holds under live scarcity, memory Loop 1 (S14) sits in maturity through January 4, 2027, skill Loop 2 holds 4/4 ATIF tests green, and the Layer 3 Rust scanner is flagged **`rollback_candidate`** after dropping to 1.92× (1.78–2.24) at idle.
{: .text-justify}

### What you can clone and run in 10 seconds today (v3.2 public repository)

I updated the sanitized public companion [`tatanlabra/penta-agent` (profile v3.2)](https://github.com/tatanlabra/penta-agent) with the core runnable modules behind this post—strictly separated from my private control plane: longitudinal 95% CI watch (`scripts/autopoiesis_longitudinal.py`, `specs/migrations-watch.json`), in-memory DuckDB and fail-closed hooks (`scripts/query_telemetry.py`, `specs/telemetry-views.sql`, `scripts/record_tool_telemetry.py`, `scripts/rotate_memory_logs.sh`, `examples/hooks-telemetry-template.json`), decoupled Layer 3 recall (`scripts/session_recall_layer3.py`, `scripts/redaction_primitives.py`, `tools/layer3-fastscan/`), and a compact-card compiler (`examples/memory_blocks_compiler.py`). With Python 3.11+ and zero Qdrant or API keys, two commands run in under ten seconds: `python3 examples/demo_parte_v.py` (fail-closed hook redaction, Layer 3 verbatim search, `<= 2 KB` cards, and automatic `rollback_candidate` flagging using stdlib only, plus zero-file in-memory DuckDB SQL when optional `pip install -r requirements-optional.txt` is installed—otherwise that step is explicitly skipped) and `python3 examples/reproduce_part_v_stats.py` (recomputes to the decimal, from `examples/part_v_published_metrics.json`, all four **Run 3** idle 95% CIs, the **15/15 Wilson** interval, `p = 0.00195`, and the `rollback_candidate` verdict). Private transcripts, my host-coupled Qdrant/Ollama indexer (`experience_memory.py`), local paths, and private project names remain excluded.
{: .text-justify}

Three explicit boundaries keep this account honest:
{: .text-justify}

1. **Proven today:** a reproducible loop translating systems theory into code gates, quantifying uncertainty with 95% CIs (clustered and Wilson), querying 183,157 rows in memory without duplicate DBs, closing live telemetry at the source, and letting measurements challenge a costly migration.
2. **NOT proven yet:** multi-month longitudinal series do not exist yet, S14's 30-day maturity window ends January 4, 2027, Codex's hook awaits its one-time `/hooks` trust approval (with its isolated MCP bridge pending), and Loop 2 needs broader skill coverage.
3. **What forces a course change:** if upcoming biweekly checks confirm Rust does not justify its upkeep over pure Python, I disable it via `PENTA_LAYER3_RUST_BIN=off`; and if maintaining the monitors ever costs more time and quota than it saves, the scaffolding gets pruned without nostalgia.

In the end, the line between real autopoiesis and hype is simple: **a system evolves for real only when you build your own measurements so they are allowed to prove you wrong.**
{: .text-justify}

[^nota-atif]: **What is ATIF (*Agent Trajectory Interchange Format*):** a structured schema capturing a real sequence of agent steps and tool failures without storing private payloads. In `penta-agent` it turns a recurring slip into a reproducible test that must fail first (red) and passes a patch only when it turns green cleanly.
[^nota-simhash]: **What is SimHash:** a compact 64-bit numeric fingerprint summarizing text so near-duplicate passages produce nearly identical hashes. It groups repetitions in milliseconds without spending LLM quota.
[^nota-indice-invertido]: **What is an inverted index:** it works like the subject index at the back of a book—instead of scanning nearly two thousand indexed chunks (drawn from the 573 monitored sources) one by one on every query, it maps each term directly to the chunks containing it.
[^nota-ic-cluster]: **Why query-clustered confidence intervals (cluster bootstrap):** when benchmarking 52 queries repeated 3 times (156 calls), repetitions of the same query are not independent. Resampling whole queries—keeping all 3 repetitions together—avoids understating true variance and yields more honest error bars.

---

## References

[^ashby1956]: Ashby, W. Ross. 1956. [*An Introduction to Cybernetics*](https://pespmc1.vub.ac.be/books/IntroCyb.pdf). Chapman & Hall (open digital edition via Principia Cybernetica Web, Vrije Universiteit Brussel).
[^chen2023]: Chen, Lingjiao, Matei Zaharia, and James Zou. 2023. ["FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance"](https://arxiv.org/pdf/2305.05176). arXiv preprint, May 2023 (working paper, not peer-reviewed). [DOI](https://doi.org/10.48550/arXiv.2305.05176) · [Scholar](https://scholar.google.com/scholar_lookup?title=FrugalGPT%3A+How+to+Use+Large+Language+Models+While+Reducing+Cost+and+Improving+Performance&doi=10.48550%2FarXiv.2305.05176)
[^chhikara2025]: Chhikara, Prateek, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav. 2025. ["Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory"](https://arxiv.org/pdf/2504.19413). arXiv preprint, April 2025 (working paper, not peer-reviewed). [DOI](https://doi.org/10.48550/arXiv.2504.19413) · [Scholar](https://scholar.google.com/scholar_lookup?title=Mem0%3A+Building+Production-Ready+AI+Agents+with+Scalable+Long-Term+Memory&doi=10.48550%2FarXiv.2504.19413)
[^goodhart1984]: Goodhart, Charles A. E. 1984 [1975]. ["Problems of Monetary Management: The U.K. Experience"](https://doi.org/10.1007/978-1-349-17295-5_4). In *Monetary Theory and Practice: The U.K. Experience*, 91–121. Macmillan Press (orig. Reserve Bank of Australia, 1975). [DOI](https://doi.org/10.1007/978-1-349-17295-5_4) · [Scholar](https://scholar.google.com/scholar_lookup?title=Problems+of+Monetary+Management%3A+The+UK+Experience&doi=10.1007%2F978-1-349-17295-5_4)
[^huggingface2026]: Hugging Face. 2026. [*funes: Durable Memory for Your AI Coding Agents* (version 1.15.0+dev)](https://github.com/huggingface/funes). Open-source repository on GitHub.
[^luhmann1998]: Luhmann, Niklas. 1998 [1997]. [*Die Gesellschaft der Gesellschaft*](https://search.worldcat.org/title/37906965). Suhrkamp Verlag (orig. 1997; stw paperback, 1998).
[^maturana1984]: Maturana, Humberto R., and Francisco J. Varela. 1987 [1984]. [*The Tree of Knowledge: The Biological Roots of Human Understanding*](https://search.worldcat.org/title/12314331). Shambhala (orig. *El árbol del conocimiento*, Editorial Universitaria, 1984).
[^miller2024]: Miller, Evan. 2024. ["Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations"](https://arxiv.org/pdf/2411.00640). arXiv preprint, November 2024 (working paper, not peer-reviewed). [DOI](https://doi.org/10.48550/arXiv.2411.00640) · [Scholar](https://scholar.google.com/scholar_lookup?title=Adding+Error+Bars+to+Evals%3A+A+Statistical+Approach+to+Language+Model+Evaluations&doi=10.48550%2FarXiv.2411.00640)
[^packer2023]: Packer, Charles, Sarah Wooders, Kevin Lin, et al. 2023. ["MemGPT: Towards LLMs as Operating Systems"](https://arxiv.org/pdf/2310.08560). arXiv preprint, October 2023 (working paper, not peer-reviewed; conceptual basis of Letta). [DOI](https://doi.org/10.48550/arXiv.2310.08560) · [Scholar](https://scholar.google.com/scholar_lookup?title=MemGPT%3A+Towards+LLMs+as+Operating+Systems&doi=10.48550%2FarXiv.2310.08560)
[^rasmussen2025]: Rasmussen, Preston, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, and Daniel Chalef. 2025. ["Zep: A Temporal Knowledge Graph Architecture for Agent Memory"](https://arxiv.org/pdf/2501.13956). arXiv preprint, January 2025 (working paper, not peer-reviewed; Graphiti engine). [DOI](https://doi.org/10.48550/arXiv.2501.13956) · [Scholar](https://scholar.google.com/scholar_lookup?title=Zep%3A+A+Temporal+Knowledge+Graph+Architecture+for+Agent+Memory&doi=10.48550%2FarXiv.2501.13956)
[^xu2026]: Xu, Ruiyao, Yanfei Chen, Zhongying CuiZhu, et al. 2026. ["Harness²: Recursive Agent Harnessing for an Open World"](https://arxiv.org/pdf/2610.14224). arXiv preprint, October 2026 (working paper, not peer-reviewed). [DOI](https://doi.org/10.48550/arXiv.2610.14224) · [Scholar](https://scholar.google.com/scholar_lookup?title=Harness%5E2%3A+Recursive+Agent+Harnessing+for+an+Open+World&doi=10.48550%2FarXiv.2610.14224)
[^zonnchen2025]: Zönnchen, Benedikt, Mariya Dzhimova, and Gudrun Socher. 2025. ["From Intelligence to Autopoiesis: Rethinking Artificial Intelligence through Systems Theory"](https://www.frontiersin.org/journals/communication/articles/10.3389/fcomm.2025.1585321/pdf). *Frontiers in Communication* 10:1585321. [DOI](https://doi.org/10.3389/fcomm.2025.1585321) · [Scholar](https://scholar.google.com/scholar_lookup?title=From+intelligence+to+autopoiesis%3A+rethinking+artificial+intelligence+through+systems+theory&doi=10.3389%2Ffcomm.2025.1585321)

<style>
.post3-evidence .page__content > p,
.post3-evidence .page__content > ul > li,
.post3-evidence .page__content > ol > li,
.post3-evidence .page__content blockquote p {
  text-align: justify;
  hyphens: auto;
}
</style>
