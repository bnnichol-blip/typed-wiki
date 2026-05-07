---
name: Wikilink three-filter discipline (manual edges need the same rigor as auto-inference)
description: Before adding any wikilink based on a body-text mention, apply three filters (factually correct + structural + load-bearing). Body-text co-occurrence is not an edge, even when added by hand.
type: concept
cluster: strategic-hygiene
status: active
---

**Rule:** Before adding any `[[wikilink]]` or frontmatter edge (`key_contacts`, `key_threads`, `supersedes`, `origin`) based on a body-text mention in node A pointing at node B, all three filters must pass:

1. **Factually correct** — the body line that triggered the link consideration must be true. Stale or misattributed content cannot bootstrap an edge.
2. **Structural** — the relationship between A and B is direct (A↔B), not transitive ("both connected through a shared third node"). Transitive co-occurrence is not an edge.
3. **Load-bearing** — the connection meaningfully changes how either node should be understood. Future-me reading A genuinely needs a one-click path to B because the relationship affects A's interpretation, not just because both nodes happen to share a context.

If any filter fails, do NOT add the edge. The mention stays in body text where it belongs; nothing structural gets encoded.

**Why:** An earlier migration killed auto-generated body-text backlinks because they were authority-launder — incorrect inferred relationships compounding as future-me read them as evidence. The fix was "structural-only edges from frontmatter and explicit citations." But during a later concept-node audit, I reproduced the same failure mode **manually** by adding wikilinks based on body-text mentions without verifying the underlying line was correct. A person node contained a body line attributing a project event to that person — a misattributed line. I added a wikilink and reciprocal `key_contacts` edges in both nodes' frontmatter based on that wrong line. Three false structural edges, all encoding a wrong fact as truth, all created by following the audit logic without the filter. Same failure mode, different mechanism. The discipline rule has to be expressed as "structural-only AND load-bearing AND verified-correct edges," not just "structural-only."

**How to apply:** During any concept-node audit, wikilink-density pass, or relationship-graph cleanup, gate every edge addition on the three filters in order:
- (1) Read the body line that's prompting the link consideration. Verify the named relationship is factually correct *right now*. If the line is stale, fix the line first; the edge decision waits.
- (2) Ask: is the connection direct, or is it "both connected through X"? Transitive connections fail.
- (3) Ask: does this change interpretation of either node? Or is it narrative co-occurrence (e.g., both in the same sentence about a third topic)?

Sequencing rule: **stale-content sweep BEFORE wikilink density on the same node.** Bundling them in one pass leaks edges — reading body, finding references, verifying references, adding edges all in one motion lets the verification step get skipped because "the body says it" feels like sufficient evidence. Splitting into two sub-passes per node fixes it: (a) stale-content first (fix wrong lines, mark superseded sections, retire dead refs), (b) then wikilink density on the cleaned body.

Companion: [[structural-defense-over-rules]] — the principle that this rule structurally enforces.

**Generalizes beyond wikilinks.** The original failure was an auto-backlinks footer using case-insensitive `\b<name>\b` regex matching across all node bodies — highly-connected nodes accumulated double-digit incoming edges, mostly noise. Body-text co-occurrence is correlation, not relation. The same failure mode applies to ANY graph or knowledge-extraction system that infers connections from co-occurrence: RAG retrieval scoring, agent memory systems, knowledge-graph builders. If a connection is meaningful, it must be encoded by an intentional act (a field, a tag, a wikilink, an explicit citation) — anything inferred from prose is noise that compounds and authority-launders. Future readers treat false edges as evidence of real relationships.

**Concept→Person is the most common filter-2 violation.** When a concept rule's body wikilinks specific people as examples ("This rule was triggered by a particular shop's audit" / "An expert validated the pattern"), those edges fail filter 2 — the rule is universal, the people are associative examples, not structural to the rule itself. Default scrub unless the person IS the rule's subject. The polluted compile projection is the real cost: backlink footers in `people/<name>.md` show concept-rule backlinks suggesting a structural relationship that doesn't exist.

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

- [[2025-03-15-memory-shape-shifted|Memory shape shifted from one-file blob to typed graph]]
- [[2025-03-20-phantom-slug-fabrication|Phantom-slug fabrication caught by lint]]
- [[structural-defense-over-rules|Structural defenses beat rule additions for fixing model failure modes]]
- [[typed-wiki|typed-wiki — pattern + reference repo]]
- [[yaml-frontmatter-inner-colon|YAML inner-colon breaks unquoted string parsing]]
<!-- COMPILE:BACKLINKS:END -->
