---
name: search-content-review
description: Review or edit website text and plan topic coverage or third-party presence for SEO and AI search (GEO/AEO). Use for content audits, claims that need proof, rewrites, overlapping or duplicate posts, AI answers that misdescribe or omit a brand, query fan-out, content networks, passages, semantic triples, outbound links, brand mentions, listicles, and press syndication. Use technical-seo for crawling, routes, metadata implementation, and schemas.
---

# Search content review

Make the page useful for the intended reader and precise enough to reuse without misrepresenting it. Evaluate the text; do not pretend to simulate a search engine's ranking or an assistant's private classifier.

## 1. Establish the job

Read the target text and available context before asking questions. Identify the page's purpose, intended reader, decision or task, and success criterion. Distinguish a homepage's positioning from a case study's account of specific work. Use queries when supplied; label inferred queries as hypotheses, not search-volume data.

Keep edits within the requested scope. Private preferences and conversation context constrain the work; they are not automatically public copy. Preserve facts, voice, technical terminology, uncertainty, confidentiality, and legitimate attribution to teammates.

## 2. Inspect meaning and evidence

Before a platform-specific SEO/GEO recommendation, check its row in [SOURCES.md](SOURCES.md). Follow the relevant source's scope and current status; Google and Microsoft's advice is not one universal retrieval specification.

Read the reference that matches the task; a copy edit may need neither, a single-page audit usually needs the first, and a whole-site AI-search audit needs both. A wish to be cited does not by itself call for the second; read it when other sites, or how assistants answer today, are part of the work. Do recommend confirming that the assistant's search crawler can reach the page, which technical-seo covers:

- [TOPIC-COVERAGE.md](TOPIC-COVERAGE.md): query fan-out, semantic content networks, passages, semantic triples, and outbound links on the site's own pages.
- [OFF-SITE.md](OFF-SITE.md): AI-answer baselines, citation seed sites, non-branded and unlinked mentions, third-party listicles, and press syndication.

Treat these labels as names for work to examine, not as confirmed ranking factors. When the user names a tactic, give it an explicit disposition: apply, adapt, defer, or reject, with the evidence behind it. Use the labels in a reference for individual questions or pages, and **keep, cut, merge** and similar labels for passages.

When technical-seo is also in use, resolve in this order: wrong or conflicting facts and blocked access, then pages and markup, then off-site work.

For each substantive section, ask:

- **Purpose:** what question, decision, or necessary context does it serve? Does it add evidence, an explanation, a distinction, or useful navigation? A missing keyword does not make a section useless.
- **Identity:** can the reader tell which person, project, system, or version a statement concerns? Resolve ambiguous pronouns and inconsistent names only where they impede understanding; preserve natural language.
- **Claim:** what is asserted, by whom, under which conditions? Distinguish observed results, benchmarks, estimates, opinions, and intended behavior. Keep units, baseline, measurement conditions, and limits near the claim when relevant. Distinguish relative change from percentage points, and time saved from speed gained. Check that the named cause is what was measured.
- **Support:** do the supplied code, results, examples, or cited primary sources establish that claim? Verify technical assertions against available evidence. Check that the evidence itself is plausible: a total that does not add up or a result that contradicts its own conditions needs an answer from the owner, and suggested copy should not rely on that figure until then. Flag gaps rather than inventing metrics, credentials, citations, authorship, or certainty.
- **Contribution:** does the page offer a useful answer or first-hand explanation beyond interchangeable summaries? Show the actual decision, consequence, or evidence. Not every paragraph needs a novel fact; transitions and explanations can earn their place.

If asked to compare against search results, inspect current results and sources for the named query and locale. Describe that sample; otherwise evaluate the text without claiming a competitive gap.

## 3. Test interpretation

For consequential claims, read the heading and passage apart from the rest of the page. Identify the subject, assertion, scope, and supporting source. Show a plausible misreading if context is missing, then make the smallest correction that preserves the full meaning. This is an editorial fidelity check, not a model of chunking, retrieval, ranking, or citation probability.

When actual assistant behavior is supplied or tested, record product, model/search mode if known, date, prompt, sample size, response, and cited source. Trace an inaccurate answer to available evidence without assuming which page caused it. Separate model knowledge, retrieved information, inference, and unsupported output; one response is not a population measurement.

## 4. Make the smallest useful edit

Lead with information the reader needs; use descriptive headings and links. Choose prose, lists, steps, or tables because they fit the information. Improve vague language with supplied specifics, or remove an unsupported claim when it contributes nothing. Preserve necessary caveats and context even when a shorter extract sounds more impressive.

Propose **keep, cut, merge, move, clarify, or substantiate** with a concrete reason. Cut repetition, throat-clearing, generic superiority, and material outside the page's purpose. Before deleting, explain what the reader would lose. A supported, relevant passage can remain unchanged.

Use natural wording and consistent technical names. Assess titles, headings, descriptions, and visible authorship against the content they describe. Add relevant internal links to existing evidence and outbound links to the sources that establish external claims; flag genuinely missing material without requiring new infrastructure.

Avoid keyword stuffing, invented E-E-A-T scores, fixed word/character counts, compulsory FAQs/tables, forced synonyms, or decorative punctuation bans. Use truthful dates only for real changes; neither a refresh schedule nor an `updated` field is a prerequisite. Optional Markdown and llms.txt belong to a technical decision, not a mandatory rewrite.

## 5. Return a review engineers can act on

For an audit, give the location or short excerpt, proposed action, observed problem or lost opportunity, minimum edit, and evidence. Distinguish factual defects, editorial judgment, provider guidance, and hypotheses. Explain why retained context matters when a cut would distort it.

For authorized editing, return the scoped changes and any unresolved factual questions. Keep the report proportional to the change. Verify that names, numbers, qualifications, links, and responsibility boundaries still match the source. State what could not be verified; claim actual SEO/GEO impact only with appropriate observed data. For coverage or off-site work, return the dispositions and plan described in the reference used. If space is short, keep the defects, evidence, and fixes; drop answered questions and low-value opportunities first, and say how many were left out.
