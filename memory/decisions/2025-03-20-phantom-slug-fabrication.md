---
name: Phantom-slug fabrication caught by lint
description: A placeholder slug proposed in an earlier migration decision propagated into three frontmatter entries before anyone noticed the node file did not exist. The actual reference resolved to a different slug. All references renamed; the missing person node scaffolded.
type: decision
date: '2025-03-20'
topic: phantom-slug-fabrication
key_contacts: [example-collaborator]
pinned: true
---

**Decision:** A placeholder slug, proposed in the [[2025-03-15-memory-shape-shifted]] decision as a stand-in name for a future person node, was a fabrication. The actual reference resolved to a different slug. All references to the placeholder in frontmatter have been renamed; the [[example-collaborator]] node has been scaffolded with verified facts.

**Trace of the propagation:**

- (Earlier) `memory-shape-shifted` decision body: "Seed people files: placeholder-slug" — original fabrication, treated as a real proposed slug
- (+ 2 days) `decision-A.md` frontmatter: `key_contacts: [placeholder-slug]` — first propagation
- (+ 4 days) `decision-B.md` frontmatter: `key_contacts: [placeholder-slug]` — second propagation
- (+ 5 days) `decision-C.md` frontmatter: `key_contacts: [placeholder-slug]` — third propagation
- (+ 5 days, evening) about to scaffold a person file based on the propagated slug. Caught by an operator question: "who is this again?" Verified: the name appears nowhere in any verifiable source as the actual person's name.

**Why this matters:** Same failure-mode class as [[wikilink-three-filters]] — manual addition reproducing the body-text-inference failure the typed-wiki migration was supposed to prevent. Different mechanism (frontmatter slug instead of body-text wikilink), same root cause: a name used as if verified, propagated as if real, on its way to becoming canonical via a stub-node creation. The migration decision body was clear that the slug was a *proposal*, but subsequent frontmatter authors treated it as a confirmed name and used it without checking.

**How to apply:**

- Phantom-slug class: any frontmatter slug (`key_contacts`, `key_threads`, `supersedes`, `superseded_by`, `origin`) that points at a node file that does not exist on disk is structural debt waiting to compound. More dangerous than body-text inference because it LOOKS canonical (it is in the schema-validated frontmatter).
- Lint extension: extend `orchestrator-compile.py --lint` to fail on any frontmatter slug that does not resolve to an existing node file. Would have caught this on day one when the first propagated reference was added.
- Verification rule: before introducing a new slug into any frontmatter list, the node file the slug points at must already exist on disk OR a TODO must be captured to scaffold it within the same session. No phantom slugs.

**Companion concept:** [[wikilink-three-filters]] — the manual-addition discipline. This decision is the receipt for that lesson firing across a different mechanism.

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

- [[2025-03-15-memory-shape-shifted|Memory shape shifted from one-file blob to typed graph]]
- [[typed-wiki|typed-wiki — pattern + reference repo]]
<!-- COMPILE:BACKLINKS:END -->
