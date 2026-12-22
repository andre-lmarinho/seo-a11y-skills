# Source history

Why each skill's rules changed and what was checked at the time. Current sources and their scope stay in each skill's `SOURCES.md`; this file is for maintainers and is not installed with a single skill.

## Skill evaluation — 2026-12-22

Three fictional tasks with planted defects and decoys were run with each skill and without any skill, one run each. Both groups found every planted defect, so these tasks do not show that the skills find more. They did expose unclear rules, which were corrected: robots.txt group precedence, source-only accessibility findings, implausible source data, FAQ requests, and report size for small sites. The robots.txt rule was checked against Google's specification. The dated history moved here because it was loaded during reviews without affecting them.

## technical-seo

### Decision-rule update — 2026-10-15

Added conditional references because the initial workflow named agent formats and media without enough selection or verification criteria. The revision now distinguishes per-page coverage, full-context export, broader discovery, and API use; requires body/cache/publication checks; and separates browser images from consumer-tested social previews. The full-export acceptance checks, portfolio candidates, common image canvas, and cost/benefit decisions are engineering heuristics informed by these sources, not provider ranking rules. Sources were checked for the scope recorded in each row; examples demonstrate implementation, not a visibility uplift.

### Image reuse clarification — 2026-10-16

Rechecked [Open Graph structured properties](https://ogp.me/#structured) and [Next.js metadata](https://nextjs.org/docs/app/api-reference/functions/generate-metadata). They support image URLs and descriptive metadata without requiring a generated card. MEDIA.md now prioritizes suitable existing images and separates metadata repairs, format fallbacks, and editorial redesigns. This selection rule is an engineering heuristic; no new consumer compatibility was verified.

### Structured data and entity update — 2026-12-22

Added STRUCTURED-DATA.md because one bullet did not say how to choose a type, verify an identity link, or handle "entity stacking". The `@id` home, `sameAs` opening check, and rejection of interlinked thin profiles are engineering heuristics informed by the sources above. Added the Search generative AI control because Google now lists inclusion as a condition for its generative AI features. A trial audit of a live portfolio on the same date showed that identical repeated `@id` definitions should not be reported as defects, and added checks for blocked `sameAs` targets, shared names, and links lost in Markdown copies.

## search-content-review

### Decision-rule update — 2026-12-22

An audit found that the skill checked isolated passages but did not cover fan-out, content networks, outbound links, semantic triples, mentions, seed sources, listicles, or syndication. TOPIC-COVERAGE.md and OFF-SITE.md add them as review procedures. Public skills were read for gaps, mainly [ai-seo](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ai-seo), [claude-seo](https://github.com/AgriciDaniel/claude-seo), and [geo-skills](https://github.com/TheSmokeDev/geo-skills); the distinction between citation and recommendation, consistency of facts across surfaces, and stable prompt sets were adapted and rewritten. Fixed answer lengths, projected percentage gains, and page-per-variant tactics were not adopted because the sources above do not support them.

Trial audits of a portfolio, a documentation page, and fictional product copy on the same date led to clearer reference routing and to checks for dropped conditions, section anchors, relative figures, and owner-controlled sites. These are editorial heuristics.

## web-accessibility

### Review update — 2026-10-16

Rechecked the affected WCAG 2.2 criteria and Understanding guidance for sensory instructions, images of text, page discovery, navigation consistency, language, input purposes, and media alternatives. CHECKS.md now makes their applicability and key exceptions explicit. This improves practical selection; criterion-number coverage does not establish test coverage or conformance.

WCAG-EM 2.0, WCAG 3.0, and AccName 1.2 publication statuses/dates were confirmed. Canonical WCAG-EM and WCAG 3.0 links were normalized; the older aliases still returned the expected documents when checked. ARIA in HTML, the Page Regions tutorial, and HTML-AAM were checked to distinguish authoring rules, informative techniques, and draft mappings. The interface description now names audit work explicitly; it is a display label, not the skill-dispatch description.

A complementary A11Y Project review prompted explicit checks for hidden focus stops, table-header associations, and shared form questions. These were verified against W3C ACT and WAI guidance; the checklist remains a secondary discovery aid rather than the authority for a WCAG failure.

### Review update — 2026-10-17

A site audit's scanner flagged an overflowing code block without an explicit focus target. Chromium 149 supplied native focus; other browsers were not tested, so no browser-specific keyboard failure was established. Rechecked ACT 0ssw9k's applicability, focus expectation, exceptions, and support notes, MDN's overflow guidance, and Shiki's documented focusable `pre` output. CHECKS.md now calls for Tab and arrow-key testing and visible focus, separates observed behavior from untested support, and allows a simple focus fallback for code that may overflow. That tradeoff does not require dynamic overflow tracking or justify tab stops and roles on arbitrary content.
