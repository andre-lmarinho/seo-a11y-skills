# Structured data and entity identity

Read when adding, reviewing, or fixing schema.org markup, or when a site, person, organization, or product is confused with another ("schema optimization", "entity stacking"). Source status is in [SOURCES.md](SOURCES.md).

## Decide what markup is for

Name the consumer and the effect before adding a type:

- **A current search feature.** Open that feature's guide and the provider's gallery. Meet its required properties; add recommended ones only when they are true and maintained. Features are withdrawn: Google stopped showing FAQ rich results in May 2026, so `FAQPage` earns none there.
- **Disambiguation.** Google documents that some `Organization` properties help distinguish one organization from another.
- **Another documented consumer**, such as a merchant feed or an internal tool.

Do not sell markup as an AI-citation tactic. Google states that generative AI search needs no structured data and has no special schema. One matched-control study of already-cited pages found no meaningful gain after adding JSON-LD; it does not cover pages that were not being cited, individual types, or effects after 30 days. Existing valid markup is not a defect just because it earns no rich result: keep it if it is accurate and cheap to maintain.

If a page has no markup and no consumer needs it, record "none needed" and stop.

## Check the markup

1. Read the rendered output of each template, not only the component source. Look for duplicate or conflicting nodes emitted by a theme, plugin, and tag manager.
2. Make the main node describe the page's main subject, with the most specific type that is true. Do not describe a listing page as one product or a company page as an article.
3. Compare every value with the visible page: names, prices, availability, ratings, authors, dates. Markup for content readers cannot see breaks Google's guidelines. Fix the source of the disagreement rather than one copy.
4. For ratings, trace where the reviews came from; printing the number on the page does not make it eligible. Google requires ratings sourced directly from users, excludes ratings aggregated from other sites, and does not show stars for `LocalBusiness` or `Organization` pages whose own entity controls the reviews.
5. Prefer fewer complete, accurate properties to many partial ones. Omit an unknown value.
6. Validate twice: schema.org validity, then the target feature's own test. Neither proves the feature will show.

## Connect entities

"Entity stacking" is a practitioner label, not a standard. The useful part is a consistent identity that can be checked from several independent places:

- Pick one page as the entity's home, such as the home or about page. Give the entity one stable `@id` and use it everywhere. Within a page, other nodes can refer to it by `@id`. Repeating the same definition on several pages is fine, since a consumer may read only one of them; conflicting definitions are the defect.
- State relationships that are true and visible: `author`, `publisher`, `worksFor`, `founder`, `brand`, `isPartOf`. Use `about` for a page's subject and `mentions` for something it only refers to.
- Use `sameAs` only for pages that unambiguously identify the **same** entity: official profiles, a registry record, an existing Wikidata or Wikipedia entry. A partner, a customer, an article about the topic, or a person with the same name is not `sameAs`.
- Open each target. Confirm that it resolves, describes the same entity, agrees on name and core facts, and links back when the platform allows it. A login wall or challenge page can return 200: read the body and mark that target unverified. Report conflicts with the page that needs correction.
- For a person or a shared name, search the name, record who else holds it, and choose one true descriptor (role, place, field) to use on the site and in external bios.
- Check products and sites the entity owns: whether they credit it and describe themselves as the main site does.
- Keep separate entities separate: a founder and their company, a product and its maker, a current brand and its predecessor.

Do not create stacks of thin profiles, documents, or microsites that link to each other to imitate authority. Do not create or edit a Wikipedia article for the client; its conflict-of-interest guideline strongly discourages that. A missing knowledge-base entry is not a defect when the entity does not meet that project's inclusion rules.

## Finish

Report each template checked, the type and consumer, mismatches with visible content, `sameAs` targets opened, and tests run. Keep valid markup, feature eligibility, an observed rich result, and any visibility change as separate claims.
