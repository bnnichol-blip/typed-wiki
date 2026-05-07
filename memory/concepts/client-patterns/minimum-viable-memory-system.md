---
name: Minimum-viable memory system for a client repo
description: Ship-shape that enables recursive learning without handing over the full personal system. Roughly 450 lines total.
type: concept
cluster: client-patterns
status: active
---

Ship-shape that enables recursive learning inside a client repo without handing over the full personal system.

**Why:** Clients want their AI to compound. A full personal Orchestrator system has cross-project audits, personal context, and rituals that are inappropriate to port. The minimum viable shape strips those while keeping the recursive learning loop intact.

**How to apply:** Five components:

1. `MEMORY.md` at the repo root — a lightweight index and a "where we left off" pickup pointer.
2. `SESSION_WRAP.md` with a five-step protocol (gather, summarize, update pickup, audit for recursive capture, commit). The audit step is where recursion happens.
3. `memory/` with typed files (feedback, pattern, reference, workflow), a README, TEMPLATES with copy-paste frontmatter, and two or three seed files.
4. A short CLAUDE.md edit pointing at the system.
5. A `welcome-{user}.md` in `memory/` for first-contact onboarding.

Roughly 450 lines total. Typed frontmatter + stable filenames + one-concept-per-file gives you sockets for a future RAG layer, vector DB, or chat-bot integration without structural change.

**Validated at scale:** A consulting engagement ran the protocol for a full week of daily sessions with the client engineer driving. Output: 11 verbatim-feedback files, 6 pattern files, 5 daily morning briefs, a project-close post-mortem. Memory survived multiple context resets without information loss.

**Where this fits relative to typed-wiki:** This is the cut-down for client repos. The full typed-wiki pattern is for a personal system where you control the schema and discipline. The minimum-viable version is for a client where you ship the rails and the client's team operates the loop. Same family, different scope.

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

*No incoming references yet.*
<!-- COMPILE:BACKLINKS:END -->
