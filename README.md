# typed-wiki

Memory for Claude Code. Six typed directories, three disciplines, one compile step.

The pattern is documented in full in the companion essay at [bennichol.com/typed-wiki](https://bennichol.com/typed-wiki). This repo ships the skeleton: the directory structure, the YAML schema, the compile script, the discipline rules, a small set of example nodes.

## What's in here

```
typed-wiki/
├── orchestrator-compile.py     # Portable compile script
├── orchestrator.toml.example   # Config stub (paths, schema, output targets)
├── requirements.txt            # PyYAML + tomli (Python 3.10 backport)
├── CLAUDE.md.example           # Template wiring the system into Claude Code
├── CONTEXT.md                  # Demo synthesis surface (KEY_RELATIONSHIPS, DOMAIN_STATUS)
├── TOOLS.md                    # Demo synthesis surface (LESSONS_INDEX)
├── POSTURE.md                  # Demo synthesis surface (ACTIVE_THREADS)
├── pre-commit.example          # Pre-commit hook (graceful-degrade)
├── docs/
│   ├── typed-wiki.md           # The companion essay
│   └── claude-words.md         # Companion essay told from inside the model
└── memory/
    ├── MEMORY.md               # Demo index
    ├── concepts/{cluster}/     # Cross-cutting patterns (5 example clusters)
    ├── decisions/              # Append-only dated decisions (3 examples)
    ├── feedback/               # Operational rules (2 examples)
    ├── people/                 # Relationships (1 example stub)
    ├── projects/               # Active and historical projects (1 example)
    └── reference/              # External pointers (1 example)
```

## Quick start

```bash
git clone https://github.com/bnnichol-blip/typed-wiki.git
cd typed-wiki
pip install -r requirements.txt

# Schema validation (no writes)
python orchestrator-compile.py --lint

# Drift check on synthesis surfaces (no writes; non-zero exit on drift)
python orchestrator-compile.py --check

# Regenerate COMPILE-marker sections + per-node backlinks footers
python orchestrator-compile.py
```

The repo ships with a working example tree. All four commands exit 0 on a fresh clone with no edits.

## Architecture

Six typed directories live under `memory/`. Each contains markdown nodes with YAML frontmatter and a body. The directory is part of the type:

- `people/` — relationships (`type: person`)
- `projects/` — active and historical projects (`type: project`)
- `concepts/{cluster}/` — cross-cutting patterns (`type: concept`, 5 example clusters)
- `decisions/` — append-only dated direction-changes (`type: decision`)
- `feedback/` — operational rules (`type: feedback`)
- `reference/` — external pointers and lookup tables (`type: reference`)

Every node carries required frontmatter (`name`, `description`, `type`). Type-specific fields layer on top. The frontmatter is load-bearing. It drives lint, it drives compile, it drives recall.

In the body, wikilinks (`[[slug]]` or `[[slug|Display Name]]`) are first-class structural edges. The compile script reads them and writes a backlinks footer at the bottom of every node, so the bidirectional view of the graph stays current without hand-maintenance.

Synthesis files (`CONTEXT.md`, `TOOLS.md`, `POSTURE.md`, `memory/MEMORY.md`) carry sections bracketed by `<!-- COMPILE:NAME:BEGIN/END -->` markers. Those sections regenerate from the typed nodes on every compile. Hand-edits inside markers get overwritten. To change a compiled section, edit the source nodes.

## Three disciplines

The shape of the substrate matters less than the disciplines that keep it stable.

**Structural references only.** Edges come from frontmatter (`key_contacts`, `supersedes`, `key_threads`, `origin`) or from explicit wikilinks. Body-text mentions do not create edges. The graph counts only what is encoded as graph.

**Decisions are append-only.** A direction-change goes in `decisions/YYYY-MM-DD-{topic}.md` with proper frontmatter. Never edit a prior decision's body. To retire a decision, add `superseded_by: [new-decision-slug]` to its frontmatter and write a new dated decision. The body stays as the historical record of what was true at the time.

**Wikilink three-filter.** Before adding a wikilink edge, three filters must pass. (1) The relationship is factually true. (2) The edge encodes a structural step in graph navigation. (3) The edge is load-bearing. Removing it would meaningfully degrade the graph's ability to answer questions.

The `--lint` mode enforces a phantom-slug check — every frontmatter slug reference must resolve to an existing node file. The lint extension was the immune response to a real failure mode (a placeholder slug propagated through three frontmatter entries before anyone noticed the node didn't exist).

## Configuration

The script reads `orchestrator.toml` if present, falling back to env vars and defaults. See `orchestrator.toml.example` for the full shape.

Resolution order (top wins):

1. `ORCHESTRATOR_MEMORY_DIR` / `ORCHESTRATOR_PROJECT_ROOT` env vars
2. `./orchestrator.toml` in the working directory
3. `orchestrator.toml` at the path given by `ORCHESTRATOR_CONFIG_FILE`
4. Defaults: `./memory` and `./` relative to the script

## Wiring it into Claude Code

Copy `CLAUDE.md.example` to `CLAUDE.md` (or merge with your existing one) and edit the pointer paths. Claude Code auto-loads `CLAUDE.md` at session start, so the auto-loaded surfaces are short and the deep nodes get pulled in on demand.

For a pre-commit hook that refuses commits when COMPILE markers drift:

```bash
cp pre-commit.example .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

The hook gracefully degrades — if the script is missing, the hook exits 0.

## License

MIT. Take the pattern. Build your own factory.

## Companion essays

- [The pattern, told as architecture](docs/typed-wiki.md) — the public essay at bennichol.com/typed-wiki
- [The pattern, told from inside the model](docs/claude-words.md) — first-person POV from a Claude operating on the substrate

## Not a product

This is a pattern, not a product. There is no roadmap, no SaaS, no support contract. The shape is stable. The disciplines are stable. The system keeps changing as the lessons land.

If the pattern earns a v2, it will ship as a new essay, not as breaking changes here. Fork at will.
