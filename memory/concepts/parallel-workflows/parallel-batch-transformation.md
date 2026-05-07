---
name: Parallel batch transformation
description: For N sibling documents needing the same transformation, spawn N agents with identical comprehensive brief. Roughly 3x speedup vs serial.
type: concept
cluster: parallel-workflows
status: active
---

For N sibling documents needing the same transformation (Markdown to HTML, schema migration per-record, per-vertical research briefs), spawn N general-purpose agents with an identical comprehensive brief.

**Why:** Sequential transformation blocks on every file. Parallel transformation isolates per-file work. Roughly 3x speedup vs serial. The brief discipline (template, voice, sanitization, checklist) makes the parallelism safe.

**How to apply:** Brief contents: source path, target path, template to copy verbatim, voice rules, sanitization rules, reporting checklist. Three rules:

- (a) Agents can write to DIFFERENT sibling files concurrently. Same-file concurrent writes race.
- (b) Cross-file references land in a follow-up integration commit, not in the parallel pass.
- (c) Each agent reports a validation checklist before commit.

Generalizes to any "fan-out the same operation across N targets" workload where the per-target work is independent and the brief is canonical.

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

*No incoming references yet.*
<!-- COMPILE:BACKLINKS:END -->
