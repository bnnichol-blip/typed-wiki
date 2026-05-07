---
name: Memory shape shifted from one-file blob to typed graph
description: CLAUDE.md grew past 40KB and recall got worse. The fix was changing the shape — six typed directories, YAML frontmatter, wikilinks as first-class edges, a compile step regenerating synthesis surfaces from the typed nodes.
type: decision
date: '2025-03-15'
topic: memory-shape-shifted
key_threads: [typed-wiki]
superseded_by: [2025-04-01-cluster-taxonomy-extended]
pinned: true
---

**Decision:** The memory substrate shifted from a single hand-edited markdown file (CLAUDE.md, plus a few siblings) to a graph of typed nodes with YAML frontmatter. Six typed directories live under `memory/`. A small Python compile script regenerates synthesis sections in the auto-loaded surfaces from the typed nodes.

**Why:** The blob hit 40KB and recall got worse as the file grew. Tighter writing helped for a week. The actual fix was changing the shape so relationships become first-class structural edges rather than prose that has to be re-derived every session.

**What changed:**

- New directories under `memory/`: `people/`, `projects/`, `concepts/{cluster}/`, `decisions/`, `feedback/`, `reference/`.
- YAML frontmatter required on every node: `name`, `description`, `type`. Type-specific fields layer on top.
- `[[wikilinks]]` are first-class structural edges. Compile script and the typed-wiki viewer both treat them as edges.
- New compile script: regenerates `<!-- COMPILE:NAME:BEGIN/END -->` marker sections from the typed nodes. Hand-edits inside markers get overwritten on next compile.
- Pre-commit hook: refuses commits where the markers have drifted from source nodes.
- Per-node backlinks footer regenerates on every compile.

**What did not change:**

- The expectation that operators read CLAUDE.md at session start. The file is shorter now (a pointer file) but still the entry point.
- Authority: the operator decides what goes in. The compile step is mechanical.

**Three discipline rules emerged from the migration:**

1. Structural references only — body-text mentions do not create edges.
2. Decisions are append-only — never edit a prior decision's body; supersede via frontmatter.
3. Wikilink three-filter — see [[wikilink-three-filters]] for the rule that hardened this.

**Open questions left for the next direction-change:**

- Which concept clusters are load-bearing vs. accidental? (Resolved later — see [[2025-04-01-cluster-taxonomy-extended]].)
- How aggressive should the lint be? (Resolved by the [[2025-03-20-phantom-slug-fabrication]] incident — phantom-slug check was added.)

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

- [[2025-03-20-phantom-slug-fabrication|Phantom-slug fabrication caught by lint]]
- [[2025-04-01-cluster-taxonomy-extended|Cluster taxonomy extended — added tool-gotchas]]
- [[typed-wiki|typed-wiki — pattern + reference repo]]
<!-- COMPILE:BACKLINKS:END -->
