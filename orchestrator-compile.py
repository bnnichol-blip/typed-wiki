#!/usr/bin/env python3
"""orchestrator-compile — deterministic memory-wiki compile step.

Reads `memory/**/*.md`, regenerates managed sections (bracketed by
`<!-- COMPILE:NAME:BEGIN/END -->`) across configured target files, and adds
a BACKLINKS footer to every node. No LLM calls, no network, no caching.

Modes:
  (default) read sources, regenerate sections, write atomically
  --check   read-only, exit non-zero on drift
  --lint    read-only schema validation
  --verbose extra logging

Config resolution (top wins):
  1. ORCHESTRATOR_MEMORY_DIR / ORCHESTRATOR_PROJECT_ROOT env vars
  2. ./orchestrator.toml in the current working directory
  3. orchestrator.toml at the path given by ORCHESTRATOR_CONFIG_FILE
  4. Defaults: ./memory and ./ relative to script
"""
from __future__ import annotations
import argparse, os, re, sys, tempfile
from pathlib import Path
from collections import Counter, defaultdict
import yaml

try:
    import tomllib  # Python 3.11+
except ModuleNotFoundError:
    try:
        import tomli as tomllib  # 3.10 backport
    except ModuleNotFoundError:
        tomllib = None  # No tomllib + no tomli → defaults-only path

# ---------------------------------------------------------------------------
# Config loading
# ---------------------------------------------------------------------------

DEFAULTS = {
    "paths": {"memory_dir": "./memory", "project_root": "./"},
    "outputs": {
        "context_md": "CONTEXT.md",
        "tools_md": "TOOLS.md",
        "posture_md": "POSTURE.md",
        "memory_md": "memory/MEMORY.md",
    },
    "schema": {
        "required_common": ["name", "description", "type"],
        "exclude_dirs": ["_archive", "_drafts", "raw"],
        "clusters": [
            "collaboration", "parallel-workflows", "strategic-hygiene",
            "client-patterns", "tool-gotchas",
        ],
        "type_required": {
            "person": ["role", "relationship"],
            "project": ["status"],
            "concept": ["cluster"],
            "decision": ["date"],
            "feedback": ["applies_to"],
            "reference": [],
        },
    },
}


def _deep_merge(base: dict, overlay: dict) -> dict:
    out = dict(base)
    for k, v in overlay.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_config() -> dict:
    cfg = DEFAULTS
    cfg_path_env = os.environ.get("ORCHESTRATOR_CONFIG_FILE")
    cwd_path = Path.cwd() / "orchestrator.toml"
    candidate = None
    if cfg_path_env and Path(cfg_path_env).exists():
        candidate = Path(cfg_path_env)
    elif cwd_path.exists():
        candidate = cwd_path
    if candidate and tomllib is not None:
        try:
            with open(candidate, "rb") as f:
                cfg = _deep_merge(cfg, tomllib.load(f))
        except Exception as e:
            print(f"WARN: failed to load {candidate}: {e}", file=sys.stderr)
    # Env-var overrides (always win)
    if os.environ.get("ORCHESTRATOR_MEMORY_DIR"):
        cfg["paths"]["memory_dir"] = os.environ["ORCHESTRATOR_MEMORY_DIR"]
    if os.environ.get("ORCHESTRATOR_PROJECT_ROOT"):
        cfg["paths"]["project_root"] = os.environ["ORCHESTRATOR_PROJECT_ROOT"]
    return cfg


CFG = load_config()
AUTO_MEM = Path(os.path.expanduser(CFG["paths"]["memory_dir"])).resolve()
PROJECT_ROOT = Path(os.path.expanduser(CFG["paths"]["project_root"])).resolve()


def _resolve_target(name: str) -> Path:
    raw = CFG["outputs"].get(name, "")
    if not raw:
        return PROJECT_ROOT / name  # fallback
    p = Path(os.path.expanduser(raw))
    return p if p.is_absolute() else (PROJECT_ROOT / p).resolve()


TARGETS = {
    "CONTEXT.md": _resolve_target("context_md"),
    "TOOLS.md": _resolve_target("tools_md"),
    "POSTURE.md": _resolve_target("posture_md"),
    "MEMORY.md": _resolve_target("memory_md"),
}
EXCLUDE_DIRS = set(CFG["schema"]["exclude_dirs"])
CLUSTERS = list(CFG["schema"]["clusters"])
REQUIRED_COMMON = set(CFG["schema"]["required_common"])
TYPE_REQUIRED = {k: set(v) for k, v in CFG["schema"]["type_required"].items()}

# ---------------------------------------------------------------------------
# Parse + load
# ---------------------------------------------------------------------------

def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"): return {}, text
    end = text.find("\n---\n", 4)
    if end < 0: return {}, text
    try: fm = yaml.safe_load(text[4:end]) or {}
    except yaml.YAMLError: fm = {}
    return fm, text[end + 5:]

def load_node(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)
    return {"path": path, "rel": path.relative_to(AUTO_MEM).as_posix(), "slug": path.stem, "fm": fm, "body": body, "raw": text}

def in_scope(path: Path) -> bool:
    parts = path.relative_to(AUTO_MEM).parts
    return not any(p in EXCLUDE_DIRS for p in parts) and path.suffix == ".md" and path.name != "MEMORY.md"

def discover_nodes() -> list[dict]:
    if not AUTO_MEM.exists():
        print(f"WARN: memory_dir {AUTO_MEM} does not exist", file=sys.stderr)
        return []
    return [load_node(p) for p in AUTO_MEM.rglob("*.md") if in_scope(p)]

# ---------------------------------------------------------------------------
# Lint
# ---------------------------------------------------------------------------

STRUCTURAL_FIELDS = ["key_contacts", "supersedes", "superseded_by", "key_threads", "origin"]

def lint(nodes: list[dict]) -> list[str]:
    errs = []
    valid_slugs = {n["slug"] for n in nodes}
    for n in nodes:
        fm, rel = n["fm"], n["rel"]
        if not fm: errs.append(f"{rel}: missing or unparseable frontmatter"); continue
        for f in REQUIRED_COMMON - fm.keys(): errs.append(f"{rel}: missing required field '{f}'")
        t = fm.get("type")
        if t in TYPE_REQUIRED:
            for f in TYPE_REQUIRED[t] - fm.keys(): errs.append(f"{rel}: type={t} missing field '{f}'")
        # type-vs-directory consistency
        top = n["path"].relative_to(AUTO_MEM).parts[0]
        expected = {"people": "person", "projects": "project", "decisions": "decision",
                    "feedback": "feedback", "reference": "reference", "concepts": "concept"}.get(top)
        if expected and t and t != expected:
            errs.append(f"{rel}: type={t} but in {top}/ (expected {expected})")
        # Phantom-slug check: every frontmatter slug reference must resolve to an existing node.
        # Only check list-shaped fields — string-shaped 'origin' is freeform descriptive prose.
        for field in STRUCTURAL_FIELDS:
            val = fm.get(field)
            if not isinstance(val, list): continue
            for v in val:
                s = str(v).strip()
                if s.endswith(".md"): s = s[:-3]
                if "/" in s: s = s.rsplit("/", 1)[-1]
                if s and s != n["slug"] and s not in valid_slugs:
                    errs.append(f"{rel}: frontmatter '{field}' references phantom slug '{s}' (no matching node file)")
    return errs

# ---------------------------------------------------------------------------
# Section builders
# ---------------------------------------------------------------------------

def first_paragraph(body: str) -> str:
    body = body.lstrip()
    if body.startswith("# "): body = body.split("\n", 1)[1].lstrip() if "\n" in body else ""
    para = body.split("\n\n", 1)[0].strip()
    return para if para else "(no body)"

def build_key_relationships(nodes: list[dict]) -> str:
    people = sorted([n for n in nodes if n["fm"].get("type") == "person"], key=lambda n: n["slug"])
    if not people: return "*No people nodes yet.*"
    out = ["| Name | Role | Status | Current state | Last touched |", "|------|------|--------|---------------|--------------|"]
    for p in people:
        fm = p["fm"]
        out.append(f"| [{fm.get('name', p['slug'])}](memory/people/{p['path'].name}) "
                   f"| {fm.get('role', '?')} | {fm.get('status', '?')} "
                   f"| {(fm.get('current_state') or first_paragraph(p['body']))[:120]} "
                   f"| {fm.get('last_touched', '?')} |")
    return "\n".join(out)

def build_domain_status(nodes: list[dict]) -> str:
    projects = [n for n in nodes if n["fm"].get("type") == "project"]
    if not projects: return "*No project nodes yet.*"
    by_status = defaultdict(list)
    for p in projects: by_status[p["fm"].get("status", "unknown")].append(p)
    out = []
    for status in ["active", "parked", "archived", "unknown"]:
        if not by_status[status]: continue
        out.append(f"\n### {status.title()} ({len(by_status[status])})\n")
        for p in sorted(by_status[status], key=lambda n: n["slug"]):
            fm = p["fm"]
            cs = (fm.get("current_state") or first_paragraph(p["body"]))[:200]
            out.append(f"- **[{fm.get('name', p['slug'])}](memory/projects/{p['path'].name})** — {cs}")
    return "\n".join(out).strip()

def build_active_threads(nodes: list[dict]) -> str:
    active = [n for n in nodes if n["fm"].get("type") == "project" and n["fm"].get("status") == "active"]
    if not active: return "*No active project nodes yet.*"
    out = []
    for p in sorted(active, key=lambda n: n["slug"]):
        fm = p["fm"]
        cs = (fm.get("current_state") or first_paragraph(p["body"]))[:300]
        contacts = fm.get("key_contacts") or []
        contacts_str = " · contacts: " + ", ".join(f"[{c}](memory/people/{c}.md)" for c in contacts) if contacts else ""
        out.append(f"### [{fm.get('name', p['slug'])}](memory/projects/{p['path'].name}){contacts_str}\n\n{cs}\n")
    return "\n".join(out)

def build_lessons_index() -> str:
    out = []
    for cluster in CLUSTERS:
        cdir = AUTO_MEM / "concepts" / cluster
        if not cdir.exists(): continue
        files = sorted(cdir.glob("*.md"))
        out.append(f"\n### {cluster.replace('-', ' ').title()} ({len(files)})\n")
        for f in files:
            n = load_node(f)
            out.append(f"- [{n['fm'].get('name', n['slug'])}](memory/concepts/{cluster}/{f.name})")
    return "\n".join(out).strip()

def build_where_left_off() -> str:
    decisions_dir = AUTO_MEM / "decisions"
    if not decisions_dir.exists(): return "*No decisions yet.*"
    sessions = sorted(decisions_dir.glob("*-session-*.md"), reverse=True)
    if sessions: return first_paragraph(load_node(sessions[0])["body"])
    all_decisions = sorted(decisions_dir.glob("*.md"), reverse=True)
    if all_decisions: return f"*Most recent decision:* [{all_decisions[0].stem}](memory/decisions/{all_decisions[0].name})"
    return "*No decisions yet.*"

def build_directory_map(nodes: list[dict]) -> str:
    counts = defaultdict(int)
    for n in nodes:
        top = n["path"].relative_to(AUTO_MEM).parts[0]
        counts[top] += 1
    arch = len(list((AUTO_MEM / "_archive").glob("*.md"))) if (AUTO_MEM / "_archive").exists() else 0
    lines = [
        f"- `people/` — strategic relationship context ({counts['people']} files)",
        f"- `projects/` — active and historical projects ({counts['projects']} files)",
        f"- `concepts/` — cross-cutting patterns, {len(CLUSTERS)} clusters ({counts['concepts']} files)",
        f"- `decisions/` — append-only dated decisions ({counts['decisions']} files)",
        f"- `feedback/` — operational rules ({counts['feedback']} files)",
        f"- `reference/` — external pointers + lookup tables ({counts['reference']} files)",
        f"- `_archive/` — stale/superseded ({arch} files, not in active load path)",
    ]
    return "\n".join(lines)

def build_most_loaded(nodes: list[dict]) -> str:
    active_projects = [n for n in nodes if n["fm"].get("type") == "project" and n["fm"].get("status") == "active"]
    if not active_projects: return "*No active project nodes yet to count from.*"
    slug_count: Counter = Counter()
    by_slug = {n["slug"]: n for n in nodes}
    for p in active_projects:
        body = p["body"]
        for slug in by_slug:
            if slug == p["slug"]: continue
            if re.search(r"\b" + re.escape(slug) + r"\b", body): slug_count[slug] += 1
    top = [(s, c) for s, c in slug_count.most_common() if c >= 2][:10]
    if not top: return "*No nodes referenced 2+ times across active projects yet.*"
    out = []
    for slug, count in top:
        n = by_slug[slug]
        out.append(f"- [{n['fm'].get('name', slug)}](memory/{n['rel']}) ({count} active-project mentions)")
    return "\n".join(out)

def build_pinned_reading(nodes: list[dict]) -> str:
    pinned = [n for n in nodes if n["fm"].get("pinned") is True]
    if not pinned: return "*No pinned files. Add `pinned: true` to frontmatter to surface here.*"
    return "\n".join(f"- [{n['fm'].get('name', n['slug'])}](memory/{n['rel']})" for n in sorted(pinned, key=lambda n: n["slug"]))

# ---------------------------------------------------------------------------
# COMPILE marker replacement + per-node backlinks
# ---------------------------------------------------------------------------

def replace_section(text: str, name: str, content: str) -> tuple[str, bool]:
    pattern = re.compile(rf"(<!-- COMPILE:{name}:BEGIN -->)(.*?)(<!-- COMPILE:{name}:END -->)", re.DOTALL)
    m = pattern.search(text)
    if not m: return text, False
    new_block = f"{m.group(1)}\n{content}\n{m.group(3)}"
    if m.group(0) == new_block: return text, False
    return text[:m.start()] + new_block + text[m.end():], True

BACKLINKS_RE = re.compile(r"<!-- COMPILE:BACKLINKS:BEGIN -->.*?<!-- COMPILE:BACKLINKS:END -->", re.DOTALL)
LINK_RE = re.compile(r"\]\([^)]*?([a-zA-Z0-9_-]+)\.md\)")
WIKILINK_RE = re.compile(r"\[\[([a-zA-Z0-9_-]+)(?:#[^\]|]*)?(?:\|[^\]]+)?\]\]")

def outgoing_edges(node: dict, valid_slugs: set) -> set:
    """Edges from this node, derived from frontmatter fields + markdown/wikilink references.
    No body-text inference — every edge is intentional (frontmatter or explicit citation)."""
    out: set = set()
    fm = node["fm"] or {}
    for field in STRUCTURAL_FIELDS:
        val = fm.get(field)
        if not isinstance(val, list): continue
        for v in val:
            s = str(v).strip()
            if s.endswith(".md"): s = s[:-3]
            if s in valid_slugs and s != node["slug"]: out.add(s)
    scan_text = BACKLINKS_RE.sub("", node["raw"])
    for regex in (LINK_RE, WIKILINK_RE):
        for m in regex.finditer(scan_text):
            slug = m.group(1)
            if slug in valid_slugs and slug != node["slug"]: out.add(slug)
    return out

def build_backlinks_index(nodes: list[dict]) -> dict[str, list[str]]:
    valid_slugs = {n["slug"] for n in nodes}
    incoming: dict[str, set[str]] = defaultdict(set)
    for source in nodes:
        for target in outgoing_edges(source, valid_slugs):
            incoming[target].add(source["slug"])
    return {k: sorted(v) for k, v in incoming.items()}

def render_backlinks(source_slugs: list[str], by_slug: dict) -> str:
    if not source_slugs: return "*No incoming references yet.*"
    lines = []
    for s in source_slugs:
        name = (by_slug[s]["fm"].get("name") or s).replace("|", "-").replace("[", "(").replace("]", ")")
        lines.append(f"- [[{s}|{name}]]")
    return "\n".join(lines)

def update_node_backlinks(node: dict, content: str) -> tuple[str, bool]:
    text = node["raw"]
    block = f"<!-- COMPILE:BACKLINKS:BEGIN -->\n## Backlinks\n\n{content}\n<!-- COMPILE:BACKLINKS:END -->"
    if BACKLINKS_RE.search(text):
        new_text = BACKLINKS_RE.sub(lambda m: block, text)
    else:
        new_text = text.rstrip() + "\n\n---\n\n" + block + "\n"
    return new_text, new_text != text

SECTIONS = {
    "CONTEXT.md": [("KEY_RELATIONSHIPS", build_key_relationships), ("DOMAIN_STATUS", build_domain_status)],
    "TOOLS.md": [("LESSONS_INDEX", lambda n: build_lessons_index())],
    "POSTURE.md": [("ACTIVE_THREADS", build_active_threads)],
    "MEMORY.md": [("WHERE_LEFT_OFF", lambda n: build_where_left_off()), ("DIRECTORY_MAP", build_directory_map),
                  ("MOST_LOADED", build_most_loaded), ("PINNED_READING", build_pinned_reading)],
}

def atomic_write(path: Path, content: str):
    tmp = tempfile.NamedTemporaryFile("w", delete=False, dir=path.parent, encoding="utf-8", suffix=".tmp")
    try: tmp.write(content); tmp.flush(); os.fsync(tmp.fileno()); tmp.close(); os.replace(tmp.name, path)
    except Exception:
        try: os.unlink(tmp.name)
        except OSError: pass
        raise

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true"); ap.add_argument("--lint", action="store_true"); ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()
    nodes = discover_nodes()
    if args.verbose:
        print(f"Memory dir: {AUTO_MEM}")
        print(f"Project root: {PROJECT_ROOT}")
        print(f"Discovered {len(nodes)} nodes")
    errs = lint(nodes)
    if errs:
        if args.lint or args.verbose:
            for e in errs: print(f"LINT: {e}", file=sys.stderr)
        if args.lint: sys.exit(1)
    elif args.lint: print(f"Lint clean: {len(nodes)} nodes."); sys.exit(0)
    drift = []; regenerated = 0
    for fname, sections in SECTIONS.items():
        target = TARGETS[fname]
        if not target.exists():
            if args.verbose: print(f"  skip {fname}: target {target} missing")
            continue
        text = target.read_text(encoding="utf-8"); orig = text
        for name, builder in sections:
            content = builder(nodes)
            text, changed = replace_section(text, name, content)
            if changed:
                regenerated += 1
                if args.verbose: print(f"  regen {fname}::{name}")
        if text != orig:
            if args.check: drift.append(fname)
            else: atomic_write(target, text)
    # Per-node BACKLINKS footer
    incoming_idx = build_backlinks_index(nodes)
    by_slug = {n["slug"]: n for n in nodes}
    node_updates = 0; node_drift = []
    for n in nodes:
        sources = incoming_idx.get(n["slug"], [])
        new_text, changed = update_node_backlinks(n, render_backlinks(sources, by_slug))
        if not changed: continue
        if args.check: node_drift.append(n["rel"])
        else:
            atomic_write(n["path"], new_text); node_updates += 1
            if args.verbose: print(f"  backlinks {n['rel']} ({len(sources)} refs)")
    if args.check:
        if drift or node_drift:
            if drift: print(f"DRIFT (sections): {', '.join(drift)}", file=sys.stderr)
            if node_drift: print(f"DRIFT (backlinks): {len(node_drift)} nodes", file=sys.stderr)
            sys.exit(1)
        print(f"Compile clean. {len(nodes)} nodes, {regenerated} sections in sync."); sys.exit(0)
    print(f"Compiled. {len(nodes)} nodes scanned, {regenerated} sections regenerated, {node_updates} backlinks updated, {len(errs)} lint warnings.")

if __name__ == "__main__":
    try: main()
    except Exception as e: print(f"ERROR: {e}", file=sys.stderr); sys.exit(2)
