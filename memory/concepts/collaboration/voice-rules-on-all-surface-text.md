---
name: Voice rules apply to ALL user-visible text, not just paragraph prose
description: Banned-list voice rules apply to ANY user-visible string — titles, button labels, link text, image alt text, table headers, social card copy, slug text. Easy to skip in label or title contexts because they read as "metadata," but visitors see them.
type: concept
cluster: collaboration
status: active
---

**Rule:** The banned-list voice rules apply to ANY user-visible text, not just paragraph prose. Every title, button label, link text, image alt text, table header, social card title, OG meta tag, slug text, breadcrumb, and tooltip is subject to the same scan.

**Failure shape this prevents:** voice rules feel like they apply to "writing" — paragraphs, sentences, drafts. Titles and labels feel like "metadata." That distinction is wrong from the visitor's perspective. The visitor sees the title and the paragraph at the same time.

**Why:** Mid-flow drafting of a Featured-card title introduced an em dash that the voice scan would have caught earlier in any paragraph context. The em dash looked invisible because the title felt like metadata, not prose. The voice scan habit needs to fire on titles, button labels, link text, image alt text, table headers, ANY user-visible string.

**How to apply:**

- Before saving any user-visible string (not just before publishing a draft), run the voice scan: em dashes, semicolons, hedging, jargon, this-not-that constructions, the canonical LLM voice tells.
- The scan applies to: page titles, OG titles, OG descriptions, meta descriptions, button labels, link text, image alt text, table headers, breadcrumbs, tooltips, error messages, form placeholders, slugs, file names of user-facing artifacts.
- If you typed it and a visitor will see it, scan it.

**Future structural defense:** voice rules as a deploy-time linter pass would catch these mechanically. Until that ships, scan-before-type discipline. See [[voice-scan-before-publish]] for the operational rule.

Companion to [[structural-defense-over-rules]] — the principle that catches the recurring-recall failure this rule has to fight.

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

- [[voice-scan-before-publish|Voice scan before publish — every visitor-facing string]]
- [[yaml-frontmatter-inner-colon|YAML inner-colon breaks unquoted string parsing]]
<!-- COMPILE:BACKLINKS:END -->
