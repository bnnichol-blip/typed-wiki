---
name: typed-wiki — pattern + reference repo
description: A pattern for memory and recall in Claude Code. Six typed directories, three disciplines, one compile step. The shape that broke the "context blob gets bigger, recall gets worse" pattern.
type: project
status: active
current_state: 'Pattern stable. Essay live at bennichol.com/typed-wiki. Reference repo public on GitHub. Three discipline rules documented. The repo is a vehicle for peer engagement — not a maintained product, not a SaaS.'
key_threads: [2025-03-15-memory-shape-shifted, 2025-04-01-cluster-taxonomy-extended]
---

## Current state

The pattern is stable and shipping as a public artifact. The essay lives at `bennichol.com/typed-wiki`. The reference repo is on GitHub. The discipline rules are documented in [[wikilink-three-filters]] and [[structural-defense-over-rules]].

## What this project IS

- The pattern for memory and recall, expressed as code + prose.
- A reference implementation that runs clean on a fresh machine.
- A vehicle for peer engagement (other builders read it, react, fork).

## What this project is NOT

- A SaaS.
- A product with a roadmap.
- A maintained-as-living-thing repo. The shape is stable. Forks own their forks.

## Key threads

- [[2025-03-15-memory-shape-shifted]] — the original direction change from blob to graph
- [[2025-04-01-cluster-taxonomy-extended]] — the first significant evolution after three months of use
- [[2025-03-20-phantom-slug-fabrication]] — the failure mode that made the lint extension necessary

## Three disciplines (recap)

The repo's contract for any model operating on a fork:

1. Structural references only ([[wikilink-three-filters]])
2. Decisions are append-only
3. Wikilink three-filter

Full description in the repo's CLAUDE.md template and the companion essay.

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

- [[2025-03-15-memory-shape-shifted|Memory shape shifted from one-file blob to typed graph]]
<!-- COMPILE:BACKLINKS:END -->
