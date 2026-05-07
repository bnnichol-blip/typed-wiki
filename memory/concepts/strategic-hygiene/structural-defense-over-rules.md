---
name: Structural defenses beat rule additions for fixing model failure modes
description: Hooks, skills, pre-commit lints, and auto-routes fire whether anyone is paying attention. Inline rules require recall at exactly the right moment. Default to structural for any future improvement.
type: concept
cluster: strategic-hygiene
status: active
---

**Rule:** When evaluating future improvements to how a model works on any project, prefer event-triggered enforcement (hooks, skills, pre-commit lints, auto-routes, end-of-session claim extractors) over rule additions to CLAUDE.md or memory. Structural defenses fire WITHOUT discipline from either party. Inline rules require the operator's recall and the model's reading discipline at exactly the right moment, and that joint condition fails often enough to matter.

**Why:** A mid-session diagnostic surfaced the failure mode: the model's default is synthesis from loaded context, not verification. Verification rules in CLAUDE.md only fire when the trigger is unambiguous; for fuzzy questions ("what's unfinished?"), the model reverts to synthesis. Honest split — roughly 30% prompting, 70% structural. The fix was a UserPromptSubmit hook that injects a verification reminder when current-state trigger phrases match (regex patterns, fail-open, with a bypass prefix). Verified live in the same session — fired correctly on a real trigger prompt. The hook's win: it doesn't depend on the operator recalling the rule.

**How to apply:** For any future "how do we make the model do X" question, run the filter: **"Would the model read and apply this rule at the moment it would fire?"** If the trigger is fuzzy or the cognitive load at fire-time is high, build the structural defense FIRST. Inline rules are a useful fallback once the structural piece exists.

Patterns that work as inline rules: universal-and-frequently-cited principles (charged-frame protocol, financial rigor, never-claim-current-state) where the user's framing IS the recall key.

Patterns that fail as inline rules: situational rules requiring spontaneous recall during creative work or fuzzy queries — those need hooks.

Companion: [[wikilink-three-filters]] — manual addition reproducing a failure that auto-inference created. Same family of structural-vs-rule tension.

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

- [[typed-wiki|typed-wiki — pattern + reference repo]]
- [[voice-rules-on-all-surface-text|Voice rules apply to ALL user-visible text, not just paragraph prose]]
- [[wikilink-three-filters|Wikilink three-filter discipline (manual edges need the same rigor as auto-inference)]]
<!-- COMPILE:BACKLINKS:END -->
