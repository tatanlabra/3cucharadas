---
layout: single
classes:
  - post-editorial-hero-v2
title: "Local Alternatives to a Classic LLM in 3 Spoonfuls: When They Work, When They Fail, and How to Choose"
subtitle: "I tested lightweight options on an ordinary laptop without a GPU—plain code, millisecond classifiers, and local mini-LLMs—to find out when replacing a classic LLM actually pays off."
date: 2026-11-30 23:30:00 -0300
last_modified_at: 2026-11-30 23:30:00 -0300
categories:
  - ia-herramientas
  - datos-codigo
tags:
  - ai-evaluation
  - local-inference
  - cpu
  - decision-making
  - benchmarks
  - ollama
description: "Practical guide and CPU-only tests: when plain code wins, when a 52 ms sentence classifier beats a chat model, when a local mini-LLM in reason+verdict mode shines, and when to stick with a classic LLM or a human."
excerpt: "Can lightweight local alternatives on a CPU-only laptop replace a classic LLM? The spoiler conclusion up front, three findings backed by real cases, a quick decision flowchart, and four traps to avoid."
author: clabra
author_profile: true
published: true
lang: en
locale: "en_US"
ref: jueces-decision-vs-respuestas-abiertas-cpu
permalink: /ia-herramientas/datos-codigo/jueces-decision-vs-respuestas-abiertas-cpu/
toc: true
toc_sticky: true
math: false
comments: true
entorno: "EndeavourOS x86_64 · Intel Core i7-8550U (4C/8T) · 23.19 GiB RAM · no discrete GPU · Ollama 0.40.18 · ONNX Runtime 1.31.1"
repo: https://github.com/tatanlabra/penta-agent
distribution:
  social: true
  republish: []
visual_id: jueces-decision-vs-respuestas-abiertas-cpu
visual_ref: jueces-decision-vs-respuestas-abiertas-cpu
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: generated
header:
  overlay_image: /assets/images/heroes-v2/jueces-decision-vs-respuestas-abiertas-cpu/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/jueces-decision-vs-respuestas-abiertas-cpu/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser: /assets/images/heroes-v2/jueces-decision-vs-respuestas-abiertas-cpu/teaser-1280x720.webp
  teaser_mobile: /assets/images/heroes-v2/jueces-decision-vs-respuestas-abiertas-cpu/teaser-mobile-640x360.webp
  og_image: /assets/images/heroes-v2/jueces-decision-vs-respuestas-abiertas-cpu/og-1200x630.webp
  og_image_alt: "Nocturnal editorial illustration of a wooden desk with a slim laptop, a warm lamp, and three luminous trays sorting cards and dossiers locally, while only three violet documents rise toward the night clouds outside the window."
---

<style>
  :root {
    --j2-surface: #fffaf0;
    --j2-surface-sub: #f4efe4;
    --j2-ink: #26354c;
    --j2-muted: #526176;
    --j2-border: rgba(38, 53, 76, 0.16);
    --j2-teal: #176b7b;
    --j2-green: #24714f;
    --j2-rose: #a83b55;
    --j2-violet: #6755c4;
    --j2-amber: #8a5a00;
  }
  html[data-theme="dark"],
  html[data-theme="academic-night"],
  body.dark-theme {
    --j2-surface: #20242c;
    --j2-surface-sub: #161920;
    --j2-ink: #f2f5f8;
    --j2-muted: #b5beca;
    --j2-border: rgba(242, 245, 248, 0.14);
    --j2-teal: #64d8e9;
    --j2-green: #72d6a4;
    --j2-rose: #f08ca3;
    --j2-violet: #a79cff;
    --j2-amber: #f1c75b;
  }
  .page__content > p,
  .page__content > ul > li,
  .page__content > ol > li,
  .page__content blockquote p {
    text-align: justify;
    hyphens: auto;
  }
  .page__content .jev2-spoiler {
    margin: 1.25rem 0 1.45rem;
    padding: 1rem 1.15rem;
    border-radius: 10px;
    background: var(--j2-surface);
    border: 1px solid var(--j2-border);
    border-left: 4px solid var(--j2-teal);
    text-align: left;
  }
  .page__content .jev2-spoiler p {
    margin: 0 0 0.65rem;
    text-align: left;
  }
  .page__content .jev2-spoiler ol {
    margin: 0.45rem 0 0;
    padding-left: 1.25rem;
  }
  .page__content .jev2-spoiler li {
    margin-bottom: 0.35rem;
    text-align: left;
  }
  .page__content .jev2-spoiler li:last-child {
    margin-bottom: 0;
  }
  .page__content .jev2-spoiler-title {
    margin: 0 0 0.5rem;
    font-size: 0.92rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    text-transform: uppercase;
    color: var(--j2-teal);
  }
  .page__content .jev2-table-wrap {
    margin: 1.15rem 0 1.35rem;
  }
  .page__content .jev2-table-wrap .tabla-desliza > table,
  .page__content .jev2-table-wrap table {
    width: 100%;
    min-width: 0;
    max-width: 100%;
    table-layout: auto;
    border-collapse: collapse;
    font-size: 0.87rem;
    line-height: 1.45;
    margin: 0;
    background: var(--j2-surface);
    border: 1px solid var(--j2-border);
    border-radius: 8px;
  }
  @media (max-width: 47.99em) {
    .page__content .jev2-table-wrap .tabla-desliza > table {
      min-width: 32rem;
    }
  }
  .page__content .jev2-table-wrap th,
  .page__content .jev2-table-wrap td {
    padding: 0.55rem 0.68rem;
    border-bottom: 1px solid var(--j2-border);
    text-align: left;
    vertical-align: top;
    overflow-wrap: break-word;
  }
  .page__content .jev2-table-wrap th {
    background: var(--j2-surface-sub);
    color: var(--j2-ink);
    font-weight: 700;
  }
  .page__content .jev2-table-wrap tr:last-child td {
    border-bottom: none;
  }
  .page__content figure.jev2-figure {
    width: 100%;
    box-sizing: border-box;
    margin: 1.4rem 0;
    padding: 0.75rem;
    border-radius: 10px;
    background: var(--j2-surface);
    border: 1px solid var(--j2-border);
    transition: border-color 140ms ease;
  }
  .page__content .jev2-figure:hover {
    border-color: var(--j2-teal);
  }
  .page__content figure.jev2-figure a.image-popup,
  .page__content figure.jev2-figure picture {
    display: block;
    width: 100%;
  }
  .page__content .jev2-figure a.image-popup {
    cursor: zoom-in;
    text-decoration: none;
  }
  .page__content figure.jev2-figure img {
    width: 100%;
    height: auto;
    display: block;
    border-radius: 6px;
  }
  .page__content .jev2-figure figcaption {
    margin-top: 0.65rem;
    font-size: 0.88rem;
    line-height: 1.45;
    color: var(--j2-muted);
    text-align: left;
  }
  .page__content .jev2-case-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1rem;
    margin: 1.25rem 0;
  }
  @media (max-width: 720px) {
    .page__content .jev2-case-grid { grid-template-columns: 1fr; }
  }
  .page__content .jev2-case-card {
    padding: 0.95rem 1.05rem;
    border-radius: 10px;
    background: var(--j2-surface);
    border: 1px solid var(--j2-border);
    border-top: 4px solid var(--j2-violet);
    font-size: 0.91rem;
    line-height: 1.48;
    text-align: left;
  }
  .page__content .jev2-case-card--closed { border-top-color: var(--j2-green); }
  .page__content .jev2-case-card h4 {
    margin: 0 0 0.4rem !important;
    font-size: 0.98rem !important;
    color: var(--j2-ink);
  }
  .page__content .jev2-badge {
    display: inline-block;
    padding: 0.1rem 0.48rem;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 700;
    background: var(--j2-surface-sub);
    border: 1px solid var(--j2-border);
    color: var(--j2-teal);
    margin-bottom: 0.4rem;
  }
  .page__content details.tech-note {
    margin: 1rem 0 1.3rem;
    padding: 0.72rem 0.95rem;
    border-radius: 8px;
    background: var(--j2-surface-sub);
    border: 1px solid var(--j2-border);
    font-size: 0.89rem;
    text-align: left;
  }
  .page__content details.tech-note > summary {
    cursor: pointer;
    font-weight: 700;
    color: var(--j2-teal);
  }
</style>

{% include post-takeaway.html
  lang="en"
  gloss_hint=true
  lead="An ordinary laptop without a GPU can replace a cloud LLM for document screening—provided you pick the lightest layer that fits each task (plain code, a millisecond classifier, or a local mini-LLM) and save the cloud or a human for open judgment."
  c1="**Direct statements:** uncompressed mDeBERTa-v3 (FP32) fed declarative statements (QA2D) scores 88.7% on 150 external XNLI-es pairs in 52.6 ms—roughly 40 times faster than a local mini-LLM—though it drops to 67.0% on 200 compound rules."
  c2="**Multi-condition rules:** asking for a short reason before the verdict in JSON lifts gemma4 to 88.8% on 80 unseen cases (0 false approvals) and preserves 87.5% of diagnostic details; reversing that order drops accuracy by 16.3 points."
  c3="**One-to-two-page documents:** a local gate saves 40.3% to 76.1% of human review time, yet beats the cloud on speed only on passages under 150 words, and only phi4-mini has well-calibrated internal confidence (≥ 90%)."
%}

When you want AI to screen contracts, applications, support tickets, or drafts, the easiest option is sending everything to a classic LLM (a large language model in the cloud, such as ChatGPT or Claude). Sending every document outside, however, brings per-call fees, wait times, and privacy limits. The practical question is whether a lighter tool running on an ordinary laptop—using only its CPU (the standard processor inside any computer) and no GPU (no dedicated graphics card for heavy AI math)—can take over that job.
{: .text-justify}

Figure 1 maps that choice in three successive filters (the backstory on why an earlier local committee stalled is in [this post](/ia-herramientas/datos-codigo/jueces-locales-cpu-laya-vega-arc/)). Read it from top to bottom and take the right-hand exit on the first row that fits your case: whenever an exact rule settles the answer—a date, an amount, or a file ID—no AI beats a plain line of code. The three spoonfuls test the remaining three exits.
{: .text-justify}

<figure class="jev2-figure">
  <a class="image-popup post3-theme-link"
     href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-en-light-desktop.svg"
     data-light-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-en-light-desktop.svg"
     data-dark-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-en-dark-desktop.svg"
     aria-label="Enlarge Figure 1: decision tree">
    <picture>
      <source class="post3-theme-source"
              media="(max-width: 47.99em)"
              srcset="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-en-light-mobile.svg"
              data-light-srcset="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-en-light-mobile.svg"
              data-dark-srcset="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-en-dark-mobile.svg">
      <img class="post3-theme-image"
           src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-en-light-desktop.svg"
           data-light-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-en-light-desktop.svg"
           data-dark-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-en-dark-desktop.svg"
           width="1158" height="1023"
           alt="Decision flowchart with three successive filters to choose between plain deterministic code (0 ms), an uncompressed sentence classifier (52 ms), a local mini-LLM on CPU (2 to 13 s), or a classic LLM and human review."
           loading="eager" decoding="async">
    </picture>
  </a>
  <figcaption><strong>Figure 1</strong> (click to enlarge) — Quick decision tree. Whenever an exact rule decides (date, amount, ID, or file), no AI beats a plain <code>if</code> in zero milliseconds; the three spoonfuls test the remaining three exits.</figcaption>
</figure>

---

## Spoonful 1: For Direct Statements, a Tiny Classifier Beats Chat Models

Suppose you need to sort thousands of headlines, reviews, or short claims—under 512 tokens (word pieces; 512 roughly equals one short page)—to check whether one sentence backs up or contradicts another. That task does not require a chat model. A much smaller family called {% include gloss-term.html lang="en" term="NLI" def="Natural Language Inference: compact classifiers that compare two sentences in a single pass and score entailment, contradiction, or neutrality without generating prose." example="It checks a rule against a short fact in ~52 ms on CPU with no chat loop." %}, short for Natural Language Inference (a lightweight program that never chats: it simply compares two sentences and scores whether the second confirms, contradicts, or does not follow from the first), is built specifically for it[^note-nli].
{: .text-justify}

I tested two of these classifiers—mDeBERTa-v3 (Laurer et al. 2024) and nli-deberta-v3-small (He, Gao, and Chen 2023)—against two local chat mini-LLMs (phi4-mini and gemma4) across two separate sets: two hundred Spanish rules I wrote myself and one hundred fifty external pairs from XNLI-es (a public Spanish sentence benchmark created by other researchers, with none of my writing; Bowman and Dahl 2021). On those external statements, the lightweight classifier beat the local chat models by twenty to thirty-three percentage points and ran roughly forty times faster.
{: .text-justify}

If it works so well, **why do teams discard it by mistake?** Because two silent setup errors wreck its results without throwing any error message:
{: .text-justify}

1. **Asking questions instead of stating claims.** These classifiers are trained to compare two statements, not a question against a passage. Fed "Is the sky blue?", they tend to default to "Indefinite". Rewriting each question as a statement—a technique known as {% include gloss-term.html lang="en" term="QA2D" def="Question-Answering to Declarative: rewriting yes/no questions as affirmative statements so inputs match the sentence-pair format NLI models were trained on." example="Turning ‘Does the contract require encryption?’ into ‘The contract requires encryption’ cut false approvals from 50 to 24." %} (turning questions into declarative sentences; Demszky, Guu, and Liang 2018)—cut false approvals (cases the model waves through even though they actually fail) by more than half.
2. **Compressing the model file without checking it.** To save memory, people often grab an 8-bit compressed file called {% include gloss-term.html lang="en" term="INT8" def="A quantized weight format that rounds 32-bit floating-point numbers (FP32) to 8-bit integers, cutting memory to roughly a quarter at the risk of breaking sensitive classifiers." example="On mDeBERTa-v3, switching from FP32 to INT8 dropped rule accuracy from 67.0% to 30.0%." %} (which rounds the model's internal numbers so it takes up less room) instead of the original uncompressed 32-bit version called FP32[^note-quantization]. On mDeBERTa-v3, that compression broke basic judgment: given "El cielo es azul" and "El cielo es rojo", it assigned less than a fifth of its score to contradiction, whereas the uncompressed file scored nearly one hundred percent. Compressed and fed questions, it only got right the cases whose correct answer happened to be "Indefinite".
{: .text-justify}

The table gathers the exact numbers across both sets, and Figure 2 makes the flip easy to see. On the left (two hundred rules packed with negations and traps), fixing format and compression lifts the classifier by thirty-seven points, yet local chat models remain ahead. On the right (one hundred fifty external statements), the board flips completely: the fifty-two-millisecond classifier wins by a wide margin.
{: .text-justify}

<div class="jev2-table-wrap">
  <table>
    <thead>
      <tr>
        <th>Model and setup</th>
        <th>200 compound rules</th>
        <th>150 external statements (XNLI-es)</th>
        <th>Typical speed</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>mDeBERTa-v3 compressed (INT8) with questions</td>
        <td>30.0% (60/200)</td>
        <td>—</td>
        <td>~52 ms</td>
      </tr>
      <tr>
        <td>mDeBERTa-v3 uncompressed (FP32) with statements</td>
        <td>67.0% (134/200; 24 false approvals vs. 50 with questions)</td>
        <td>88.7% (133/150; 6 false approvals)</td>
        <td>52.6 ms</td>
      </tr>
      <tr>
        <td>Local phi4-mini (closed checkbox)</td>
        <td>93.0%</td>
        <td>68.7%</td>
        <td>2.2 s</td>
      </tr>
      <tr>
        <td>Local gemma4 (closed to reason+verdict)</td>
        <td>84.5% to 89.5%</td>
        <td>56.0% to 60.0%</td>
        <td>1.7 s to 4.8 s</td>
      </tr>
    </tbody>
  </table>
</div>

<figure class="jev2-figure">
  <a class="image-popup post3-theme-link"
     href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-en-light.svg"
     data-light-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-en-light.svg"
     data-dark-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-en-dark.svg"
     aria-label="Enlarge Figure 2: fast classifier vs mini-LLM">
    <img class="post3-theme-image"
         src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-en-light.svg"
         data-light-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-en-light.svg"
         data-dark-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-en-dark.svg"
         width="1260" height="580"
         alt="CPU speed versus accuracy comparing fast sentence classifiers and local mini-LLMs across 200 compound rules (left) and 150 external XNLI-es statements (right)."
         loading="eager" decoding="async">
  </a>
  <figcaption><strong>Figure 2</strong> (click to enlarge) — Left (200 rules): the arrow marks the 37-point jump after removing compression and switching to statements, yet mini-LLMs still lead. Right (150 XNLI-es statements): the 52-millisecond classifier wins at 88.7%.</figcaption>
</figure>

<details class="tech-note">
  <summary>Technical note: 2 × 2 ONNX NLI ablation, cloud slice (n=60), and sealed hashes</summary>
  <p>All four variants (<code>mdeberta-v3</code> and <code>nli-deberta-v3-small</code> in <code>FP32</code> and <code>INT8</code>) ran on CPU via <code>onnxruntime 1.31.1</code> (<code>4</code> threads) and <code>tokenizers 0.23.3</code>, calibrating <code>tau</code> strictly on the <code>100</code> calibration items (<code>tau=0.90</code> across all four) before evaluating <code>n=200</code>, <code>holdout-80</code> (where <code>mDeBERTa FP32</code> dropped to <code>43/80</code>, <code>53.75%</code>), and <code>XNLI-es</code> (<code>150</code> stratified <code>50/50/50</code> rows from <code>facebook/xnli</code>, fixed seed). On <code>QA2D n=200</code>, <code>mDeBERTa FP32</code> minus <code>INT8</code> was <code>+31.0 pp</code> (95% CI <code>[+15.5, +45.0 pp]</code>) and <code>phi4-mini</code> closed minus <code>mDeBERTa FP32</code> was <code>+26.0 pp</code> (95% CI <code>[+16.0, +36.0 pp]</code>); <code>nli-deberta-v3-small</code> rose from <code>39.0%</code> to <code>55.0%</code> in <code>FP32</code> (<code>52.0%</code> in <code>INT8</code>) and hit <code>76.0%–78.7%</code> on <code>XNLI-es</code>. On a separate <code>60</code>-case public cloud comparison (<code>F5</code>/<code>F6</code>), <code>phi4-mini</code> tied <code>OpenAI Codex</code> at <code>54/60</code> (<code>90.0%</code>, <code>1</code> FP vs. <code>0</code>, 95% CI <code>[-11.7, +11.7 pp]</code>) and topped <code>Claude Haiku</code> (<code>80.0%</code>). SHA-256 hashes are sealed in <code>P1-nli-qa2d-fp32.json</code>.</p>
</details>

In short: for sorting direct sentences, the tiny classifier is hard to beat. As soon as a rule bundles several conditions together, though, you need a local mini-LLM—and there the biggest trap is no longer which model you pick, but how you ask it to answer.
{: .text-justify}

---

## Spoonful 2: On Multi-Condition Rules, Explaining First Improves the Verdict

When a decision checks multiple requirements at once, a local mini-LLM (a compact chat model, such as phi4-mini or gemma4, that fits in an everyday laptop's memory) is the natural step up. Most setups drift toward one of two extremes, and both break down in daily use.
{: .text-justify}

Ask only for a **mute checkbox**—a bare yes or no inside {% include gloss-term.html lang="en" term="JSON" def="A structured key-value text format that lets downstream scripts parse model outputs reliably without brittle text scraping." example="An output like {reason: 'Missing second letter', verdict: 'no'} serves both automated code and human reviewers." %} (a structured text format with fixed labels so another program can read it reliably)[^note-json]—and the model runs fast, yet leaves reviewers blind to why a case failed. Go the other way and allow **open prose**, and CPU inference slows down four to six times compared with checkbox mode while becoming brittle for a script (an automated program that acts on the answer): even with a prompt (the written instruction given to the model) explicitly asking for a clean closing line, it broke that format in nearly nine out of ten cases.
{: .text-justify}

The practical middle ground is a **hybrid template** (`{"reason", "verdict"}`; Tam et al. 2024): ask for one short sentence explaining what the model found, followed by the structured verdict. Two everyday examples show why that matters:
{: .text-justify}

<div class="jev2-case-grid">
  <div class="jev2-case-card jev2-case-card--closed">
    <span class="jev2-badge">Real case · Application</span>
    <h4>Ana's scholarship</h4>
    <p><strong>Rule:</strong> GPA of 5.5 or higher, residency, and two letters. Ana attaches only one letter.</p>
    <p><strong>Mute checkbox:</strong> returns only "no" and halts the file without saying what is missing.</p>
    <p><strong>Reason + verdict:</strong> outputs a script-ready "no" and notes "missing second letter" in one line.</p>
  </div>
  <div class="jev2-case-card">
    <span class="jev2-badge">Real case · Infrastructure</span>
    <h4>The backup policy</h4>
    <p><strong>Rule:</strong> daily backup, standard encryption (AES-256), and off-site copy. System B lacks encryption.</p>
    <p><strong>Mute checkbox:</strong> returns "no" and triggers a blind alert that forces someone to dig through logs.</p>
    <p><strong>Reason + verdict:</strong> triggers the alert and attaches "missing AES-256" straight to the ticket.</p>
  </div>
</div>

Testing this format on eighty unseen cases and sixteen diagnostic tasks containing forty key details uncovered an easy-to-miss trap: **the order of those two fields matters a lot**. On gemma4, asking for the reason first and the verdict second raised accuracy by nearly eight points with zero false approvals. Swapping the two fields so the model had to pick the verdict before explaining dropped its accuracy by sixteen percentage points.
{: .text-justify}

The most plausible explanation is mechanical: writing the reason first forces the model to line up the evidence before committing; voting first turns the sentence that follows into an after-the-fact excuse. On phi4-mini both field orders held up similarly on unseen items, though asking for a reason made it more cautious on the two hundred short rules than mute mode. On diagnostic usefulness, the hybrid template captured almost as much detail as free-form prose while never breaking script-ready output.
{: .text-justify}

<div class="jev2-table-wrap">
  <table>
    <thead>
      <tr>
        <th>Output format</th>
        <th>80 unseen cases</th>
        <th>16 diagnostics (40 details)</th>
        <th>Valid JSON</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Mute checkbox (gemma4 / phi4-mini)</td>
        <td>81.3% both (65/80; 0 / 3 false approvals; 1.7 s and 2.4 s)</td>
        <td>17.5% (7/40)</td>
        <td>100%</td>
      </tr>
      <tr>
        <td>Reason + verdict (gemma4)</td>
        <td>88.8% (71/80; 0 false approvals)</td>
        <td>87.5% (35/40; 11/16 complete)</td>
        <td>100%</td>
      </tr>
      <tr>
        <td>Verdict + reason, reversed (gemma4)</td>
        <td>72.5% (-16.3 points vs. reason-first; 0 false approvals)</td>
        <td>—</td>
        <td>100%</td>
      </tr>
      <tr>
        <td>Reason + verdict / reversed (phi4-mini)</td>
        <td>85.0% / 86.3% (on 200 rules: 80.5% vs. 93.0% mute)</td>
        <td>82.5% (33/40)</td>
        <td>100%</td>
      </tr>
      <tr>
        <td>Open prose (baseline)</td>
        <td>3.6 to 6.0 times slower on the 200 rules (5.5 s and 14.9 s)</td>
        <td>90.0% (36/40)</td>
        <td>Broke closing format on 71/80</td>
      </tr>
    </tbody>
  </table>
</div>

Figure 3 puts both findings side by side: on the left, the red arrow shows gemma4's drop when the order is reversed; on the right, reason-plus-verdict nearly matches open prose on useful detail without giving up automation.
{: .text-justify}

<figure class="jev2-figure">
  <a class="image-popup post3-theme-link"
     href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-en-light.svg"
     data-light-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-en-light.svg"
     data-dark-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-en-dark.svg"
     aria-label="Enlarge Figure 3: output formats and key order">
    <img class="post3-theme-image"
         src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-en-light.svg"
         data-light-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-en-light.svg"
         data-dark-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-en-dark.svg"
         width="1260" height="570"
         alt="Comparison of output formats (mute checkbox, reason before verdict, reversed order, and open prose) on 80 unseen items alongside useful detail retention across 16 diagnostics."
         loading="eager" decoding="async">
  </a>
  <figcaption><strong>Figure 3</strong> (click to enlarge) — Left (80 unseen items): reversing reason and verdict on gemma4 costs 16.3 points. Right (16 diagnostics): reason plus verdict keeps 87.5% of useful detail versus 17.5% in mute mode, with 100% valid format.</figcaption>
</figure>

<details class="tech-note">
  <summary>Technical note: paired bootstrap intervals for hybrid formats, key order, and second open prompt</summary>
  <p>Receipts <code>E1b</code>, <code>E2</code>, <code>E3</code>, and <code>P2</code> (<code>Ollama 0.40.18</code>, <code>temperature=0</code>, <code>seed=42</code>, <code>num_predict=96</code> structured / <code>192</code> open prose, paired family bootstrap with <code>2,000</code> replicates). On <code>n=200</code>, <code>gemma4:e2b</code> hybrid hit <code>179/200</code> (<code>89.5%</code>, <code>0</code> FP, <code>4.79 s</code>; <code>+5.0 pp</code> over closed, 95% CI <code>[+0.5, +10.0 pp]</code>); on <code>holdout-80</code>, <code>{"reason", "verdict"}</code> minus <code>{"verdict", "reason"}</code> on <code>gemma4:e2b</code> was <code>+16.25 pp</code> (95% CI <code>[+1.25, +31.25 pp]</code>), versus <code>-1.25 pp</code> (CI <code>[-17.5, +15.0 pp]</code>) on <code>phi4-mini</code>. On <code>n=200</code>, <code>phi4-mini</code> hybrid minus closed was <code>-12.5 pp</code> (CI <code>[-19.5, -6.5 pp]</code>) and closed minus open <code>E2</code> was <code>+33.0 pp</code> (CI <code>[+22.5, +44.0 pp]</code>); the concise second open prompt on <code>holdout-80</code> scored <code>85.0%</code> in <code>3.68 s</code> yet broke the closing line on <code>71/80</code>. On <code>E3</code>, <code>phi4-mini</code> hybrid kept <code>33/40</code> (<code>82.5%</code>). All hybrid runs achieved <code>100%</code> valid JSON and <code>0</code> truncations.</p>
</details>

So far, those were short snippets. Real work arrives as full pages where key facts are sometimes missing and different mistakes carry very different costs. That is what the final spoonful tests.
{: .text-justify}

---

## Spoonful 3: On Long Documents, Payoff Depends on Who You Are Replacing

To move beyond short texts, I tested both mini-LLMs on sixty documents of one to two pages (between 669 and 820 words each) across three real domains: twenty software rules, twenty excerpts with tables from research articles—half checking whether prose matches a table and half checking causal claims (when a text says an action caused an outcome and you must judge whether the study design actually supports that claim)—and twenty contracts or policies. I also added thirty {% include gloss-term.html lang="en" term="minimal-flip pairs" def="Counterfactual test pairs consisting of two nearly identical passages where changing a single decisive fact must reverse the verdict between “Yes” and “No”." example="Lowering only a GPA from 5.8 to 5.2 checks whether the model tracks the actual rule rather than surface keywords." %} (two nearly identical texts where changing a single fact requires flipping the answer between "Yes" and "No", following the CheckList method; Ribeiro et al. 2020)[^note-minimal-flip].
{: .text-justify}

The first takeaway was a sharp split between strengths and weak spots. In mute mode, phi4-mini got nearly nine out of ten long documents right—excelling on software, contracts, and prose-versus-table checks—but paid heavily in time at roughly forty seconds per document, and stumbled on causal claims. By contrast, gemma4 in reason-plus-verdict mode ran three times faster (thirteen seconds per document), made zero false approvals, and won the minimal-flip pairs, yet struggled whenever a required fact was missing: instead of answering "Indefinite", it tended to answer "No".
{: .text-justify}

The second finding matters just as much in real workflows: **can the model itself tell you when it is unsure?** Each answer comes with an internal probability (the numeric confidence score the model assigns to its own verdict; Chow 1970; Geifman and El-Yaniv 2017)[^note-confidence]. On phi4-mini that signal genuinely worked: accepting its decision only when confidence reaches ninety percent or higher sends half the long documents to human review and gets every remaining decision right, a pattern that repeated on two separate benchmarks. On gemma4 the opposite happened: it reported ninety-eight to nearly one hundred percent confidence even when wrong. Never gate decisions on gemma4's internal scores.
{: .text-justify}

Finally, I weighed {% include gloss-term.html lang="en" term="net benefit" def="A Decision Curve Analysis metric that compares an automated gate against reviewing everything manually or approving everything blindly, weighted by how costly a false approval is." example="Once a false approval costs over 4.2 times a manual check, ungated phi4-mini starts losing value." %} (whether the filter actually saves time and error costs over reviewing everything by hand, accounting for how expensive a false approval is; Elkan 2001; Vickers and Elkin 2006)[^note-net-benefit] and cascade savings (Chen, Zaharia, and Zou 2023) against two very different baselines: a cloud LLM (roughly twenty seconds) and a human reviewer (roughly five minutes per document). The table summarizes the exact numbers, and Figure 4 shows domain accuracy on the left and where a local gate adds value or loses it (the pink zone) on the right.
{: .text-justify}

<div class="jev2-table-wrap">
  <table>
    <thead>
      <tr>
        <th>Test or scenario (1-to-2-page documents)</th>
        <th>phi4-mini (mute mode)</th>
        <th>gemma4 (reason + verdict)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Overall accuracy on 60 long documents</td>
        <td>88.3% (53/60; 1 false approval)</td>
        <td>0 false approvals; strong on rules and contracts</td>
      </tr>
      <tr>
        <td>Software / contracts / prose vs. table / causal claims</td>
        <td>95% / 95% / 90% / 60% (6/10)</td>
        <td>Weak on missing data: 28.6% (4/14) vs. 85.7% (12/14) on phi4</td>
      </tr>
      <tr>
        <td>30 minimal-flip pairs (Yes ↔ No)</td>
        <td>63.3% (19/30)</td>
        <td>76.7% (23/30)</td>
      </tr>
      <tr>
        <td>Median time per document on CPU</td>
        <td>39.6 s (slower than the cloud)</td>
        <td>13.3 s (3 times faster)</td>
      </tr>
      <tr>
        <td>Internal confidence as a gate (≥ 90%)</td>
        <td>Useful: 30/30 right on decided cases (0 false approvals); 94.6% (0) and 89.5% (1) out of sample</td>
        <td>Do not use: overconfident (97.7% to 99.8% even when wrong)</td>
      </tr>
      <tr>
        <td>Net-benefit limit (at 10% pass rate)</td>
        <td>Without a threshold, loses once a false approval costs over 4.2 times a review; with ≥ 90%, wins in 11/12 scenarios</td>
        <td>Wins in 11/12 scenarios (mDeBERTa on rules loses past 1.4 times)</td>
      </tr>
      <tr>
        <td>Time saved vs. cloud (20 s) and human (5 min)</td>
        <td>Beats cloud only on passages under 150 words (35% to 72% faster)</td>
        <td>Saves 40.3% of human time (179 s vs. 300 s) when half pass, and 76.1% (72 s) when 9 in 10 pass</td>
      </tr>
    </tbody>
  </table>
</div>

<figure class="jev2-figure">
  <a class="image-popup post3-theme-link"
     href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-en-light.svg"
     data-light-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-en-light.svg"
     data-dark-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-en-dark.svg"
     aria-label="Enlarge Figure 4: long documents and net benefit">
    <img class="post3-theme-image"
         src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-en-light.svg"
         data-light-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-en-light.svg"
         data-dark-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-en-dark.svg"
         width="1280" height="620"
         alt="Performance on 60 one-to-two-page documents and 30 minimal-flip pairs (left) alongside Net Benefit curves across false-approval error costs at 10% pass rate (right)."
         loading="eager" decoding="async">
  </a>
  <figcaption><strong>Figure 4</strong> (click to enlarge) — Left: domain accuracy (40 real excerpts plus 20 synthetic policies) and 30 minimal-flip pairs. Right: net benefit when 10% of cases meet the rule; entering the pink zone means the local filter loses value against reviewing everything.</figcaption>
</figure>

<details class="tech-note">
  <summary>Technical note: real sources (penta-agent & causal articles), tie-invariant AURC, ECE, and DCA</summary>
  <p>The <code>60</code> long documents (<code>long60</code>, <code>669–820</code> words) combine <code>40</code> verbatim real excerpts (<code>20</code> from <code>penta-agent</code> governance rules and <code>20</code> with real tables from my published causal inference posts: <code>10</code> claims and <code>10</code> prose-vs-table checks) plus <code>20</code> realistic synthetic policies placing evidence at the start (<code>100%</code> on <code>phi4-mini</code>), middle (<code>78.9%</code>), or end (<code>93.8%</code>). All <code>AURC</code> values use order-invariant expected error across ties. On <code>long60</code>, <code>phi4-mini</code> closed achieved <code>AURC = 0.0259</code> (<code>E-AURC = 0.0178</code>, <code>AUROC = 0.8598</code>, <code>ECE = 0.052</code>; mean confidence <code>92.6%</code> right vs. <code>74.4%</code> wrong), and out-of-sample gating at <code>p &ge; 0.90</code> among decided cases lifted <code>dir60</code> from <code>82.5%</code> (<code>3</code> FP) to <code>94.6%</code> (<code>0</code> FP; <code>AUROC = 0.7969</code>) and <code>xnli150</code> from <code>73.3%</code> (<code>7</code> FP) to <code>89.5%</code> (<code>1</code> FP; <code>AUROC = 0.7728</code>). <code>gemma4:e2b</code> hybrid scored <code>AURC = 0.2257</code> (<code>AUROC = 0.5357</code>, <code>ECE = 0.213</code>) on <code>long60</code> and <code>AUROC = 0.5128</code> on <code>dir60</code>. Across the <code>12</code> DCA cells (<code>3</code> prevalences × <code>4</code> cost ratios, <code>w = r - 1</code>, local cost <code>0.02</code> algebraically unified with expected cost), <code>gemma4</code> hybrid posted positive net utility in <code>12/12</code> cells on <code>test200</code> and <code>11/12</code> on <code>long60</code>; <code>phi4-mini</code> on <code>long60</code> rose from <code>8/12</code> (break-even <code>4.16x</code> at <code>10%</code>) to <code>11/12</code> under <code>p &ge; 0.90</code>; and <code>mDeBERTa FP32</code> on rules reached <code>5/12</code> (break-even <code>1.42x</code>). Policy <code>v4</code> remains an auditable proposal (<code>policy-v4-proposal.json</code>, two profiles); the <code>simil-jev --ollama</code> CLI stays on <code>v3</code>. All metrics are verified by <code>72</code> deterministic unit tests and receipts <code>P1</code>–<code>P4</code>.</p>
</details>

---

## Four Traps to Avoid From Day One

1. **Compressing a sentence classifier or feeding it questions.** Rewrite rules as statements, keep the uncompressed file, and always check an obvious contradiction ("El cielo es azul" versus "El cielo es rojo") before trusting it.
2. **Asking gemma4 for the verdict before the reason.** In a structured template, swapping those two lines cost sixteen percentage points on unseen cases.
3. **Trusting gemma4's confidence score or sending whole pages to phi4-mini for speed.** Use confidence gating (ninety percent or higher) only on phi4-mini; when competing against the cloud, trim the key paragraph to under one hundred fifty words first.
4. **Delegating causal judgment or piping open prose into an automated script.** Mini-LLMs excel at checking whether prose matches a table, not at judging causal validity; and free-form prose breaks formatting almost every time you try to automate it.
{: .text-justify}

## Limits and What Would Change My Mind

- **Real scope.** I tested a single CPU-only laptop, two compact local models, and fixed no-randomness runs (given the same text, the model repeats the exact same answer). I wrote the initial two hundred rules myself; forty of the sixty long documents are my own real excerpts and twenty are synthetic policies; and small subgroups of ten to thirty cases carry wide uncertainty margins (Miller 2024). The time-saving comparisons also assume fixed timings of twenty seconds for the cloud and five minutes for a human reviewer.
- **What would refute this guide.** A compact CPU model exceeding eighty-five percent accuracy on causal claims, missing facts, and minimal-flip pairs in under ten seconds with calibrated confidence—or a long-context classifier scoring above eighty-five percent on Spanish rules while keeping false approvals below two percent.
{: .text-justify}

[^note-nli]: **What an NLI (Natural Language Inference) classifier does:** unlike a chat model that generates text word by word, an NLI classifier reads two sentences together—a premise and a hypothesis—and outputs three scores that sum to one hundred percent: support, contradiction, or neutral. Because it never writes prose, it finishes in tens of milliseconds on a regular CPU.

[^note-quantization]: **What compressing a model means (INT8 vs. FP32):** models store millions of decimal numbers called weights. In FP32 (full 32-bit precision), each number keeps fine decimal detail; quantizing to INT8 (8-bit integers) rounds those numbers so the file uses roughly a quarter of the memory. On many models the rounding barely shows, but on sensitive classifiers like mDeBERTa-v3 it can shift the boundary between contradiction and neutrality.

[^note-json]: **What JSON is in an automated workflow:** a structured text record made of label-and-value pairs, such as `{"reason": "Missing second letter", "verdict": "no"}`. A program can read the verdict label reliably without guessing where the answer ends, while a human reads the reason in plain language.

[^note-minimal-flip]: **Why minimal-flip pairs matter:** a model can score well on routine benchmarks by latching onto keywords or text length instead of actually following the rule. Flipping one decisive fact—such as lowering a GPA from 5.8 to 5.2 or removing an encryption clause—tests whether the model truly tracks the condition that decides the case.

[^note-confidence]: **What calibrated confidence means:** when a model is well calibrated, predictions it rates at ninety percent confidence turn out right roughly nine times out of ten, and its confidence drops when it gets things wrong. If a model reports ninety-eight percent confidence whether it is right or wrong, it is overconfident and its score cannot reliably decide which cases need human review.

[^note-net-benefit]: **How to read net benefit (Decision Curve Analysis):** instead of looking only at raw accuracy, this method weighs the filter against two simple extremes: approving everything blindly or reviewing everything by hand. When letting one bad case slip through costs many times more than doing a manual check, a filter that makes false approvals ends up costing more than using no AI at all.

---

## References

- Bowman, Samuel R., and George Dahl. 2021. ["What Will it Take to Fix Benchmarking in Natural Language Understanding?"](https://aclanthology.org/2021.naacl-main.385.pdf) In *Proceedings of the 2021 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies*, 4843–4855. Association for Computational Linguistics. [DOI](https://doi.org/10.18653/v1/2021.naacl-main.385) · [Scholar](https://scholar.google.com/scholar_lookup?title=What+Will+it+Take+to+Fix+Benchmarking+in+Natural+Language+Understanding%3F&doi=10.18653%2Fv1%2F2021.naacl-main.385)
- Chen, Lingjiao, Matei Zaharia, and James Zou. 2023. ["FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance."](https://arxiv.org/pdf/2305.05176) arXiv preprint, May 9, 2023 (working paper, not peer-reviewed). [DOI](https://doi.org/10.48550/arXiv.2305.05176) · [Scholar](https://scholar.google.com/scholar_lookup?title=FrugalGPT%3A+How+to+Use+Large+Language+Models+While+Reducing+Cost+and+Improving+Performance&doi=10.48550%2FarXiv.2305.05176)
- Chow, C. K. 1970. ["On Optimum Recognition Error and Reject Tradeoff."](https://doi.org/10.1109/TIT.1970.1054406) *IEEE Transactions on Information Theory* 16 (1): 41–46. [Scholar](https://scholar.google.com/scholar_lookup?title=On+optimum+recognition+error+and+reject+tradeoff&doi=10.1109%2FTIT.1970.1054406)
- Demszky, Dorottya, Kelvin Guu, and Percy Liang. 2018. ["Transforming Question Answering Datasets Into Natural Language Inference Datasets."](https://arxiv.org/pdf/1809.02922) arXiv preprint, September 9, 2018 (working paper, not peer-reviewed). [DOI](https://doi.org/10.48550/arXiv.1809.02922) · [Scholar](https://scholar.google.com/scholar_lookup?title=Transforming+Question+Answering+Datasets+Into+Natural+Language+Inference+Datasets&doi=10.48550%2FarXiv.1809.02922)
- Elkan, Charles. 2001. ["The Foundations of Cost-Sensitive Learning."](https://cseweb.ucsd.edu/~elkan/rescale.pdf) In *Proceedings of the Seventeenth International Joint Conference on Artificial Intelligence (IJCAI-01)*, 973–978. Morgan Kaufmann.
- Geifman, Yonatan, and Ran El-Yaniv. 2017. ["Selective Classification for Deep Neural Networks."](https://proceedings.neurips.cc/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html) In *Advances in Neural Information Processing Systems* 30 (NIPS 2017), 4885–4894. Curran Associates.
- He, Pengcheng, Jianfeng Gao, and Weizhu Chen. 2023. ["DeBERTaV3: Improving DeBERTa using ELECTRA-Style Pre-Training with Gradient-Disentangled Embedding Sharing."](https://openreview.net/forum?id=sE-9p724lH) In *Eleventh International Conference on Learning Representations (ICLR 2023)*. Evaluated ONNX model: [cross-encoder/nli-deberta-v3-small](https://huggingface.co/cross-encoder/nli-deberta-v3-small).
- Laurer, Moritz, Wouter van Atteveldt, Andreu Casas, and Kasper Welbers. 2024. ["Less Annotating, More Classifying: Addressing the Data Scarcity Issue of Supervised Machine Learning with Deep Transfer Learning and BERT-NLI."](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05BB05555241762889825B080E097C27/S1047198723000207a.pdf/div-class-title-less-annotating-more-classifying-addressing-the-data-scarcity-issue-of-supervised-machine-learning-with-deep-transfer-learning-and-bert-nli-div.pdf) *Political Analysis* 32 (1): 84–100. Evaluated multilingual ONNX model: [MoritzLaurer/mDeBERTa-v3-base-mnli-xnli](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli). External benchmark: [facebook/xnli](https://huggingface.co/datasets/facebook/xnli). [DOI](https://doi.org/10.1017/pan.2023.20) · [Scholar](https://scholar.google.com/scholar_lookup?title=Less+Annotating%2C+More+Classifying%3A+Addressing+the+Data+Scarcity+Issue+of+Supervised+Machine+Learning+with+Deep+Transfer+Learning+and+BERT-NLI&doi=10.1017%2Fpan.2023.20)
- Miller, Evan. 2024. ["Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations."](https://arxiv.org/pdf/2411.00640) arXiv preprint, November 1, 2024 (working paper, not peer-reviewed). [DOI](https://doi.org/10.48550/arXiv.2411.00640) · [Scholar](https://scholar.google.com/scholar_lookup?title=Adding+Error+Bars+to+Evals%3A+A+Statistical+Approach+to+Language+Model+Evaluations&doi=10.48550%2FarXiv.2411.00640)
- Ribeiro, Marco Tulio, Tongshuang Wu, Carlos Guestrin, and Sameer Singh. 2020. ["Beyond Accuracy: Behavioral Testing of NLP Models with CheckList."](https://www.aclweb.org/anthology/2020.acl-main.442.pdf) In *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics*, 4902–4912. Association for Computational Linguistics. [DOI](https://doi.org/10.18653/v1/2020.acl-main.442) · [Scholar](https://scholar.google.com/scholar_lookup?title=Beyond+Accuracy%3A+Behavioral+Testing+of+NLP+Models+with+CheckList&doi=10.18653%2Fv1%2F2020.acl-main.442)
- Tam, Zhi Rui, Cheng-Kuang Wu, Yi-Lin Tsai, Chieh-Yen Lin, Hung-yi Lee, and Yun-Nung Chen. 2024. ["Let Me Speak Freely? A Study on the Impact of Format Restrictions on Large Language Model Performance."](https://aclanthology.org/2024.emnlp-industry.91.pdf) In *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track*, 1218–1236. Association for Computational Linguistics. [DOI](https://doi.org/10.18653/v1/2024.emnlp-industry.91) · [Scholar](https://scholar.google.com/scholar_lookup?title=Let+Me+Speak+Freely%3F+A+Study+On+The+Impact+Of+Format+Restrictions+On+Large+Language+Model+Performance.&doi=10.18653%2Fv1%2F2024.emnlp-industry.91)
- Vickers, Andrew J., and Elena B. Elkin. 2006. ["Decision Curve Analysis: A Novel Method for Evaluating Prediction Models."](https://doi.org/10.1177/0272989X06295361) *Medical Decision Making* 26 (6): 565–574. [Scholar](https://scholar.google.com/scholar_lookup?title=Decision+Curve+Analysis%3A+A+Novel+Method+for+Evaluating+Prediction+Models&doi=10.1177%2F0272989X06295361)
