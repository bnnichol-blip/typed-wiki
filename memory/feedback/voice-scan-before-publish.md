---
name: Voice scan before publish — every visitor-facing string
description: Before saving any user-visible string (page text, titles, button labels, link text, image alt text, slugs, OG metadata), run the voice scan against the banned list and the canonical LLM voice tells. The visitor sees titles and prose at the same time.
type: feedback
applies_to:
- writing
- public-deploy
- og-metadata
- ui-strings
status: active
---

**Rule:** Before saving any user-visible string, run the voice scan: em dashes, semicolons, hedging, jargon, this-not-that constructions, the canonical LLM voice tells.

**What "user-visible string" covers:**

- Page titles and section headings
- Button labels, link text, breadcrumbs, tooltips
- Image alt text
- Table headers and column labels
- Form placeholders and error messages
- OG titles, OG descriptions, meta descriptions
- Social card preview copy
- Slug text on URLs
- File names of user-facing artifacts

**Why this rule exists separately from the voice rules:**

The voice rules tell you what to avoid. This rule tells you when the scan fires. Without it, voice rules drift into being "rules for paragraph prose" and titles slip through.

**How to apply:**

1. Type the string.
2. Before saving (not before publishing the surrounding draft), run the scan.
3. Fix any hits.
4. Save.

If you typed it and a visitor will see it, scan it. See [[voice-rules-on-all-surface-text]] for the principle this rule operationalizes.

**Future structural defense:** A deploy-time linter that scans the build output for banned patterns (`grep -E '—|;'` plus regex for hedging tokens) would catch the misses mechanically. Until that ships, scan-before-type discipline.

---

<!-- COMPILE:BACKLINKS:BEGIN -->
## Backlinks

- [[voice-rules-on-all-surface-text|Voice rules apply to ALL user-visible text, not just paragraph prose]]
<!-- COMPILE:BACKLINKS:END -->
