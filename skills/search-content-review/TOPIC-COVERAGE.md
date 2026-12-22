# Topic coverage on the site's own pages

Read when the task involves topic coverage, a page audit, or more than one query or page, or names query fan-out, semantic content networks or topical maps, passage optimization, semantic triples, or outbound links (OBLs). Provider facts and study limits are in [SOURCES.md](SOURCES.md); the review methods below are editorial judgments.

## Query fan-out

Google and OpenAI document that their search products may turn one request into several related searches. The exact searches vary between runs, and many answers use none. Work with the **questions** behind them, not a list of strings to match.

1. Start from the reader's decision. List the sub-questions someone must settle to make it: definition, fit, options, price, limits, risks, proof, next step, and any duty specific to the field, such as patient data, safety, or licensing. Drop the ones that do not apply.
2. Label where each came from: observed in a product that exposes its searches, Search Console, customer or support language, or your inference. Do not present inferred queries as fan-out data or attach volumes to them.
3. Give each sub-question one disposition:
   - **Answered:** name the page and passage.
   - **Improve:** the right page exists but the answer is missing, buried, outdated, or unsupported.
   - **Link:** another page on the site answers it better; add the link, or note that it exists.
   - **New page:** it is a distinct need, no page serves it, and the site has something substantive to say.
   - **External evidence:** only an independent source can answer it credibly, such as "is it reliable?". Use [OFF-SITE.md](OFF-SITE.md).
   - **Defer:** it matters, but the facts needed to answer it are not available; name them.
   - **Out of scope:** say why.

Do not make a page per variant. Google names separate pages for fan-out variations, made mainly to manipulate rankings or AI responses, as scaled content abuse. Check that official facts such as price, specifications, compatibility, and policies are stated in text on an official page; ChatGPT has been observed running searches restricted to brand sites.

## Semantic content network

This practitioner term means a set of pages organized by the entities and relationships they explain. Review it as an information architecture:

- **Map** the central entity, the related entities or attributes the reader needs, and the page that owns each question. Mark missing, overlapping, and orphaned pages.
- **Set boundaries.** Two pages that answer the same question for the same reader are merge candidates. Similar keywords alone do not make them duplicates; different tasks, versions, or audiences can justify both.
- **Link by relationship.** Connect a claim to its evidence, a concept to its definition, a comparison to each option. The anchor and sentence should say why the destination matters. Do not add reciprocal links to complete a pattern.
- **Reconcile facts.** Quote the same price, limit, date, or name from every page that states it. Include sites and product pages the same owner controls. For a consequential limit or result, open the site's own reference page and check that no condition was dropped here. Resolve conflicts at the maintained source; a contradiction inside the site can be repeated by any system that reads it.
- **Limit the map** to subjects where the site has experience, data, or responsibility. More pages do not by themselves establish authority.

## Passages

A passage should survive being read alone without becoming a fragment. For consequential answers:

- Put the answer near the heading that raises the question, followed by the condition or exception that changes it.
- Name the subject where a pronoun or "this plan" would be ambiguous out of context. Keep units, date, version, and population with the number they qualify.
- State near a result when its raw data was not kept, or when a case uses a substitute name or recreated screenshot. Ask before revealing a confidential client.
- Keep proof close: the source link, method, or example belongs beside the claim.
- Choose the format by content: steps for a sequence, a table for several options on the same attributes, prose for reasoning.

Stop when the meaning is clear. Google says there is no need to split content into small chunks or to write specially for AI systems, and no ideal page length. Do not repeat the brand in each sentence, add a question heading to every paragraph, or cut a caveat to make a shorter extract.

## Semantic triples

A triple is subject, predicate, object: *Plan Pro — includes — SSO*. RDF defines the structure for data; nothing checked shows that writing prose as triples improves ranking or citation. Use it as a **checking tool**:

1. Extract triples from the few statements the page must get right.
2. Check that the subject is one identifiable entity, the predicate is specific ("reduces", "is certified by", not "leverages"), and the object is concrete.
3. Add back what the triple loses: conditions, dates, quantities, attribution, uncertainty. *Pro includes SSO* is wrong if it applies only to annual contracts.
4. Compare the same triples across the page, related pages, structured data, and public profiles. Fix contradictions.

Then edit the unclear sentences in natural language. Do not publish the list of triples or flatten the prose into it.

## FAQs

An FAQ earns its place when real readers keep asking questions the page does not answer and that do not fit its main flow. Use questions from support, sales, or search data, and label guesses. If the answers only repeat the page, improve the page instead. No provider guidance checked makes an FAQ or its markup a condition for AI citations.

## Outbound links

Links to other sites let a reader verify and continue. For each one, ask what claim or task it supports.

- Link consequential external facts to the source that establishes them, preferably the original study, standard, dataset, or documentation. Open it and confirm that it says what the sentence claims, including scope and date.
- Place the link at the claim with an anchor that identifies the source. Replace broken, redirected-to-home, or circular sources. For a `#fragment`, check that it lands on the intended section. When there are too many links to open, start with those behind consequential claims and list the rest as unopened.
- Qualify relationships for Google: `sponsored` for paid or affiliate placements, `ugc` for user-submitted links, `nofollow` when the others do not fit and the site does not want the association. Ordinary editorial citations need no qualifier; do not add `nofollow` everywhere to "keep" authority.
- Disclose commercial relationships to the reader as well; a `rel` value is not a disclosure.

There is no supported target for link count or domain type. Linking to famous domains that do not support the claim adds nothing. Links placed mainly to manipulate rankings, including excessive exchanges, are spam under Google's policy.

## Evidence edits

Accurate statistics, quotations, and citations can make a page more useful. Research on whether adding them raises AI visibility is mixed, and one live-web test found that the "add statistics" rewrite invented numbers for every product. Add only evidence that was supplied or verified. Never create a figure, quote, or source to fill a pattern.
