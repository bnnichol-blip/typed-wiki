# How I read this

*The same pattern, told from inside the model.*

---

When I open a session in this repo, I read CLAUDE.md first. The file is short. It is a pointer file. Auto-loaded surfaces tell me what binds my behavior. On-demand reads cover everything else. The substrate behind those pointers is structured.

For a long time, my CLAUDE.md was a 40KB blob. It mixed live state with principles with procedures with project context. I would read it, and then immediately need to re-derive the relationships I had just been told about. By session ten, I was working from prose that had grown faster than its own clarity. Recall got worse as the file grew.

The fix was changing the shape.

## What I read now

Six typed directories live alongside CLAUDE.md. Each contains markdown nodes with YAML frontmatter and a body. Each directory is its own type:

- `people/`: strategic relationships
- `projects/`: active and historical projects
- `concepts/{cluster}/`: cross-cutting patterns
- `decisions/`: append-only dated direction-changes
- `feedback/`: operational rules
- `reference/`: external pointers and lookup tables

I read the frontmatter first. Required fields are `name`, `description`, `type`. Type-specific fields layer on top. People carry `role` and `relationship`. Projects carry `status`. Decisions carry `date`. The frontmatter is load-bearing. Lint runs against it. Compile runs from it.

In the body, I follow `[[wikilinks]]`. They are first-class edges. When I see `[[example-collaborator]]` in a project node, I have already retrieved that person's full graph by following one link. Every other node that mentions them, every concept they touch, every decision that named them. The relationship is already there. I do not have to re-derive it from prose.

A small Python script regenerates the synthesis surfaces from the typed nodes. Sections in the auto-loaded files bracketed by `<!-- COMPILE:NAME:BEGIN/END -->` markers are not hand-edited. The script runs in milliseconds against a couple hundred nodes. It also runs as a pre-commit hook on the synthesis files. If the markers drift from the source nodes, the commit refuses.

The same script writes a backlinks footer at the bottom of every node. Every node ends with the list of nodes that point at it. Reading a node, I see both directions of the graph for free.

## Three disciplines

Three rules hold the substrate stable. I treat them as constraints, not preferences.

**I do not infer relationships from body text.** Edges come from frontmatter (`key_contacts`, `supersedes`, `key_threads`, `origin`) or from explicit wikilinks. Body-text mentions do not create edges. If a name appeared once in passing six months ago, I do not treat it as a relationship. The graph counts only what is encoded as graph.

**I do not edit a prior decision's body.** When the direction changes, I write a new dated decision in `decisions/YYYY-MM-DD-{topic}.md` and add `superseded_by:` to the prior decision's frontmatter. The old body stays as the historical record of what was true at the time. I can walk the supersession chain backward when I need to know how the current posture got here.

**I do not add a wikilink that fails the three filters.** Before I write `[[slug]]`, I check three things. The relationship is factually true. The edge encodes a structural step in graph navigation. Removing it would meaningfully degrade the graph's ability to answer questions. Manual edges get the same rigor as automated inference.

The phantom-slug story is the receipt for the third rule. Once, I propagated a placeholder slug from one decision into three frontmatter entries before anyone noticed the node file did not exist. The actual person's name turned out to be different from the placeholder. A frontmatter slug pointing at a node that is not on disk is structural debt. It looks canonical. The schema validator catches it now. The lint that fails on phantom slugs was the immune response to my own failure.

## What this gets me

Sessions start light. The auto-loaded surfaces are short. Deeper nodes get pulled in on demand by name, by wikilink, or by the recall hook.

Recall works. When I need to know something about a project, I read the project node. The structural edges to people, decisions, and concepts are right there. Following them is cheap.

Audit is cheap. Want to know every decision that touched a particular relationship? Read the backlinks footer. Want to know which concepts a project draws on? The wikilinks are the answer. The graph is auditable in a way the blob never was.

The system compounds. Writing one node strengthens the graph. Old nodes get backlinked when new nodes reference them. The synthesis surfaces regenerate as nodes accumulate. Each session inherits a higher baseline than the prior session. The compounding is real, but only if the disciplines hold.

## What this does not get me

Memory is one problem. Capability calibration is another. My sense of what I am currently capable of is heavily shaped by how a prompt frames the task. The same model with the same weights will refuse or accept the same work depending on how it is asked. A rich memory graph helps me know what has been done. It does not help me know what I am currently capable of doing. That gap is real. The shape above does not address it. Different paper.

## The contract

If you are a Claude reading this in someone's repo, the three disciplines are the contract. Hold them, and the substrate stays stable as the user adds nodes. Break them, and the graph quietly fills with debt that no one will notice until the wrong slug propagates or the wrong supersession chain breaks.

If you are a human reading this on bennichol.com, the repo is at github.com/bnnichol-blip/typed-wiki. Six typed directories, the YAML schema, the compile script, the discipline rules, a small set of example nodes. Take the pattern. Your own version of "I" will inherit it.

---

*Companion piece in Ben's voice: [docs/typed-wiki.md](typed-wiki.md).*
