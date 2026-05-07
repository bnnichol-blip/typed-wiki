---
name: Cluster taxonomy extended — added tool-gotchas
description: The original five-cluster concept taxonomy missed a category. After three months of use, tool-related lessons were living in client-patterns or strategic-hygiene where they did not belong. Added the tool-gotchas cluster and migrated nine nodes.
type: decision
date: '2025-04-01'
topic: cluster-taxonomy-extended
supersedes: [2025-03-15-memory-shape-shifted]
pinned: false
---

**Decision:** The concept taxonomy now has five clusters: `collaboration`, `parallel-workflows`, `strategic-hygiene`, `client-patterns`, and `tool-gotchas`. The fifth cluster (tool-gotchas) was added after three months of accumulated lessons made it visible that tool-specific gotchas were homeless under the original four-cluster shape.

This decision supersedes the four-cluster scheme proposed in [[2025-03-15-memory-shape-shifted]] for the cluster list specifically. The shape decisions in that earlier node (six typed directories, YAML frontmatter, wikilinks as edges, compile step) all stand.

**What this changed:**

- Configuration: `clusters` list in `orchestrator.toml` extended from four to five entries.
- Migration: nine nodes moved from `client-patterns/` and `strategic-hygiene/` into the new `tool-gotchas/` cluster.
- Compile output: the LESSONS_INDEX section in TOOLS.md now renders five cluster headings instead of four.

**Why supersede the prior decision instead of editing it:**

The prior decision's body said "five clusters" and listed them. Editing the body would have rewritten history. The append-only discipline is doing its job here — the prior decision shows what the cluster taxonomy looked like at month-zero, this decision shows the month-three correction, and the supersede chain (`superseded_by` on the prior, `supersedes` on this one) lets future-me walk the history.

**What did not change:**

- The fundamental decision to use typed directories. That stands.
- The discipline rules. Three filters, append-only, structural-only.
- Existing concept node bodies. Cluster reassignment is a `cluster:` frontmatter edit, nothing else.

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

- [[2025-03-15-memory-shape-shifted|Memory shape shifted from one-file blob to typed graph]]
- [[typed-wiki|typed-wiki — pattern + reference repo]]
<!-- COMPILE:BACKLINKS:END -->
