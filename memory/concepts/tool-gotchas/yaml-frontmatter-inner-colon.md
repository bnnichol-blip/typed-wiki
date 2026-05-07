---
name: YAML inner-colon breaks unquoted string parsing
description: An inner colon in an unquoted YAML string value reparses as a nested mapping. Wrap with quotes, swap the colon for an em dash, or use a folded or literal scalar.
type: concept
cluster: tool-gotchas
status: active
---

**Rule:** When writing YAML frontmatter values that contain prose, do NOT leave an unquoted string with an inner colon (`:`). The parser interprets the inner colon as the start of a nested mapping and the field becomes unparseable.

**Why:** Mid-session, scaffolding a person node with a `relationship:` field that contained the value `mentoring handoff explicit: [[example-collaborator]]'s opportunity passed across teams`. The inner colon after "explicit" caused PyYAML to fail. Lint surfaced "missing or unparseable frontmatter" cleanly. Same class as the [[wikilink-three-filters]] failures — the file LOOKS canonical but the parser silently rejects it, so downstream tools (compile, backlinks, phantom-slug check) skip it as if it had no frontmatter at all.

**How to apply:** Three valid fixes when a frontmatter prose value contains a colon:

- **(a) Replace inner colon with an em dash.** Cheapest. Reads identically. `mentoring handoff explicit — [[example-collaborator]]'s opportunity passed...`
- **(b) Wrap the value in single or double quotes.** `relationship: 'mentoring handoff explicit: [[example-collaborator]]...'` Requires escaping inner quotes if any.
- **(c) Use a folded `>-` or literal `|-` scalar style.** Best for multi-line prose.

Default to (a) for short prose-rich fields. The inline em dash carries the same semantic weight as the colon would, and the line stays one-liner.

(Note: em dashes in a node body are fine for the purpose of YAML parsing. The voice rules in [[voice-rules-on-all-surface-text]] apply to user-visible surface text — the typed-wiki frontmatter is system metadata, not surface text.)

**Generalizes:** any tool that writes YAML programmatically with prose-rich values is at risk — concept-node bodies, frontmatter prose fields, GitHub Actions workflow `with:` values, docker-compose `environment:` strings, k8s manifests with annotation prose. A one-line CI/lint check (warn on unquoted scalar values containing `:` outside flow shorthand) would catch this class up front. Until that ships, the discipline rule fires at write-time: when typing prose that contains a colon, pause and pick one of the three fixes above.

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

*No incoming references yet.*
<!-- COMPILE:BACKLINKS:END -->
