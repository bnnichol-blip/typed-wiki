---
name: orchestrator-compile.py CLI reference
description: Quick-reference for the compile script's command-line modes, environment variables, and config file resolution.
type: reference
status: active
---

## Modes

| Mode | Reads | Writes | Exits non-zero on |
|------|-------|--------|-------------------|
| (default) | All nodes + targets | COMPILE-marker sections + per-node BACKLINKS footers | Unrecoverable error |
| `--check` | All nodes + targets | Nothing | Drift between targets and what compile would write |
| `--lint` | All nodes | Nothing | Schema violations |
| `--verbose` | (modifier) | (modifier) | (modifier) |

## Config resolution (top wins)

1. `ORCHESTRATOR_MEMORY_DIR` env var — points at the typed-wiki tree root
2. `ORCHESTRATOR_PROJECT_ROOT` env var — points at the directory containing synthesis files
3. `./orchestrator.toml` in current working directory
4. `orchestrator.toml` at the path given by `ORCHESTRATOR_CONFIG_FILE` env var
5. Defaults: `./memory` and `./` relative to the script

## Schema fields

Required on every node:

- `name` — display name
- `description` — one-line description
- `type` — one of `person | project | concept | decision | feedback | reference`

Type-specific required fields (configurable in `orchestrator.toml [schema.type_required]`):

| Type | Required |
|------|----------|
| person | role, relationship |
| project | status |
| concept | cluster |
| decision | date |
| feedback | applies_to |
| reference | (none) |

## Structural fields (drive backlinks + lint)

These frontmatter fields encode graph edges that the compile script reads:

- `key_contacts` — list of person slugs
- `supersedes` — list of decision slugs that this node retires
- `superseded_by` — list of decision slugs that retire this node
- `key_threads` — list of project slugs
- `origin` — list (or string) for origin pointers

The phantom-slug lint check fires on list-shaped fields. String-shaped `origin` is treated as freeform descriptive prose.

## Common commands

```bash
# Validate schema (no writes; non-zero exit on lint failure)
python orchestrator-compile.py --lint

# Check for drift (no writes; non-zero exit if any compile target needs regen)
python orchestrator-compile.py --check

# Regenerate (writes COMPILE sections + backlinks footers atomically)
python orchestrator-compile.py

# All of the above with extra logging
python orchestrator-compile.py --verbose [...]
```

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

*No incoming references yet.*
<!-- COMPILE:BACKLINKS:END -->
