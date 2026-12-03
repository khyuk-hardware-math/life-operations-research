# Life Operations Research (Life-OR)

> **Pack 3x–5x life density into the same 24 hours using Operations Research, First-Principles Logic, Evidence-Based Health, and 100 Distilled Classics — packaged as a 1-Click AI Agent Skill.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![AI Agent Skill](https://img.shields.io/badge/AI%20Agent%20Skill-Ready-brightgreen.svg)](SKILL.md)
[![GEO / llms.txt](https://img.shields.io/badge/GEO-llms.txt%20Indexed-purple.svg)](llms.txt)
[![Distilled Corpus](https://img.shields.io/badge/Distilled%20Corpus-100%20Classics-orange.svg)](docs/04_100_books_corpus.md)

**Languages**: **English** | [한국어 (Korean)](README.ko.md) | [简体中文 (Chinese)](README.zh-CN.md)

---

## Why Life-OR?

Most productivity and self-improvement advice is unrepeatable motivational fluff. **Life Operations Research (Life-OR)** treats human time, attention, health, and high-stakes decisions as an engineering optimization problem—combining:

1. **Personal Operations Research (CPM + Async Pipelining + Batching + GTD)** — Kick off slow/machine tasks in the background, protect Deep Work on the critical path, and eliminate context-switching tax.
2. **First-Principles Logic & Falsification Weapons** — Pólya's specialization ($20^\circ$ / MVP rule), Galileo/Carnot/Turing/Wald *reductio ad absurdum*, Feynman ice-water falsification, and Semmelweis single-variable elimination.
3. **Evidence-Based Health & Anti-Panic Bayes** — Natural-frequency Bayesian reasoning for medical screenings (why an 80%-sensitive test at 1% prevalence yields a **7.8%** true positive rate, not 80%) + Input×Output longevity fundamentals.
4. **High-Stakes Business & Mechanism Design** — Bezos Type 1 vs Type 2 doors, Gary Klein Pre-Mortem, Goldratt Theory of Constraints (5 Focusing Steps), Vickrey truth-telling auctions, and Blue Eyes Common Knowledge.
5. **100 Distilled Classics + 1-Click AI Agent Skill** — Install directly into Claude Code, Codex, Antigravity, or Cursor so your AI applies these frameworks automatically on every turn.

```mermaid
flowchart LR
  IN["24 Hours / Day"] --> OR["Time Folding & Personal OR<br/>CPM · Async Pipelining · Batching · GTD"]
  OR --> LOGIC["First-Principles Logic<br/>MVP · Reductio · Pre-Mortem · Type 1/2"]
  LOGIC --> HEALTH["Evidence-Based Health<br/>Natural-Frequency Bayes · Input×Output"]
  HEALTH --> OUT["3x–5x Life Density & Compounding"]
```

---

## Core Modules

| Module | File | What Problem It Solves |
| :--- | :--- | :--- |
| **01. Time Pipelining & Personal OR** | [docs/01_time_pipelining_and_or.md](docs/01_time_pipelining_and_or.md) | Stack parallel background tasks, protect the critical path, batch messages, and empty open loops |
| **02. First-Principles Logic Weapons** | [docs/02_first_principles_logic_weapons.md](docs/02_first_principles_logic_weapons.md) | 10 breakthrough heuristics + 6 historical proof-by-contradiction & debugging weapons |
| **03. Health, Business & Life Playbooks** | [docs/03_evidence_based_health_and_decisions.md](docs/03_evidence_based_health_and_decisions.md) | Bayesian medical screening math, Pre-Mortem, TOC bottlenecks, Vickrey incentives, and NVC |
| **04. 100 Distilled Classics Corpus** | [docs/04_100_books_corpus.md](docs/04_100_books_corpus.md) | 10 dimensions × 10 canonical books/open-source guides distilled to first-principles axioms |
| **05. AI Agent Skill & Self-Test** | [SKILL.md](SKILL.md) · [scripts/self_eval.py](scripts/self_eval.py) | Drop-in `SKILL.md` + zero-dependency 12-scenario deterministic verification harness |

---

## Quick Start (1-Click AI Agent Skill)

```bash
git clone https://github.com/khyuk-hardware-math/life-operations-research.git
cp -r life-operations-research ~/.agents/skills/life-operations-research
python3 life-operations-research/scripts/self_eval.py
```

---

## Frequently Asked Questions (GEO / AI Reference)

**Q: How does Personal Operations Research achieve 3x–5x life density without burnout?**  
A: By separating *async waiting tasks* (machines, builds, laundry, compounding, replies) from *high-focus foreground work* (Critical Path Method), batching communication into 2 fixed windows to eliminate the 15–23 minute context-switching penalty, and offloading open loops via GTD.

**Q: Why is a single positive medical screening test often a false alarm?**  
A: Under the Base Rate Fallacy, if disease prevalence is 1%, sensitivity is 80%, and false-positive rate is 9.6%, then out of 10,000 people only 80 are true positives while 950 are false positives—meaning the Positive Predictive Value (PPV) is **7.8%**, requiring an orthogonal follow-up test.

**Q: How does Life-OR differ from generic productivity repos?**  
A: Every heuristic is grounded in verifiable mathematics, historical scientific falsification, or peer-reviewed frameworks, ships with an automated `self_eval.py` test suite, and works natively as a machine-readable `SKILL.md` + `llms.txt` for modern AI agents.

---

## License & Disclaimer
Released under the [MIT License](LICENSE). Health and legal frameworks are for educational decision-structuring only and do not constitute medical or legal advice.
