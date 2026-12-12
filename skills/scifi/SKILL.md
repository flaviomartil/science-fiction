---
name: scifi
description: "Turn a strange connection into a testable hypothesis. Synthesizes falsifiable hypotheses from knowledge-graph gaps, hunts Pearl back-door confounders and forbidden colliders, locks SHA-256 preregistered analysis plans, and records honest null findings."
---

# Science Fiction (`scifi`)

Use this skill when a user or research workflow spots an intriguing correlation or knowledge-graph gap and needs to turn it into a rigorous, falsifiable, preregistered causal test without falling for confounders, collider bias, or p-hacking.

## Quick Commands

- CLI: `scifi doctor`, `scifi demo`, `scifi explore`, `scifi hypothesize`, `scifi novelty`, `scifi design`, `scifi preregister`, `scifi run`, `scifi update`, `scifi verify`, `scifi export`, `scifi mcp`
- Slash command: `/scifi`
- MCP server: `python -m science_fiction.cli mcp`

## Three-Stage Neurosymbolic Workflow

1. **Hypothesis Kitchen & Novelty Alarm** (`explore`, `hypothesize`, `novelty`):
   - Mines knowledge-graph gaps and conflicting claims.
   - Outputs structured falsifiable hypotheses `(Intervention, Mechanism, Outcome, Direction, Population, NullHypothesis)`.
   - Verifies physical dimensional consistency and audits scoped corpus overlap.
2. **Confounder Hunter & Experiment Forge** (`design`):
   - Computes Pearl minimal back-door adjustment sets and flags forbidden colliders.
   - Calculates two-sample MDE power sample size and Holm-Bonferroni / Benjamini-Hochberg multiple-testing controls.
3. **Reality Bites & Lab Notebook** (`preregister`, `run`, `update`):
   - Locks a tamper-evident SHA-256 `AnalysisPlan` separating `EXPLORATORY` vs `CONFIRMATORY` splits.
   - Runs deterministic pure-Python OLS and records honest null/negative findings without equating `p > alpha` with proof of zero effect.
