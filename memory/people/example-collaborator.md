---
name: Example Collaborator
description: 'Stub node for the typed-wiki example tree. Stands in for any redacted person reference. Demonstrates the schema for `type: person` nodes without surfacing real identity.'
type: person
role: stand-in placeholder
relationship: example
status: active
---

**This is a stub node for the example tree.**

It exists so that frontmatter slugs like `key_contacts: [example-collaborator]` and body wikilinks like [[example-collaborator]] across the example decisions and concepts resolve cleanly to a real file. Without this stub, the phantom-slug lint would refuse the example tree.

When you fork this repo, replace this file with a real person node for someone who appears in your work. Use this template:

```markdown
---
name: Person Name
description: One-line description. Who they are, what they do, why they matter to your work.
type: person
role: their role
relationship: how this person relates to you
status: active
---

(Body: history, current state, key threads, anything load-bearing.)
```

The required frontmatter fields for `type: person` are `name`, `description`, `type`, `role`, and `relationship`. The relationship field is generic in this template. Operators with a different schema convention (e.g., `relationship_to_$user`) can override the type-required fields in their `orchestrator.toml`.

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

- [[2025-03-20-phantom-slug-fabrication|Phantom-slug fabrication caught by lint]]
- [[yaml-frontmatter-inner-colon|YAML inner-colon breaks unquoted string parsing]]
<!-- COMPILE:BACKLINKS:END -->
