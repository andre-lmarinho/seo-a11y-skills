# Sources

Checked **2026-10-15**, except rows and sections dated otherwise. Provider documentation governs claims about that provider. Product guidance can suggest an experiment; it cannot establish a universal ranking rule. The passage-interpretation test in this skill is an editorial heuristic, not an observed implementation of an AI search pipeline.

| Primary source | Status and use |
| --- | --- |
| [Google: helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) | Provider guidance. Original value, useful answers, accurate authorship, evidence, and intended audience. E-E-A-T is a quality framework, not a score this skill can calculate. |
| [Google: generative AI optimization](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) | Provider guidance. Rechecked 2026-12-22 (page updated 2026-12-02). Core Search foundations, distinctive useful content, no special wording/chunk length or AI files needed for Google; no guaranteed inclusion. Defines query fan-out; warns against separate pages for fan-out variations and against inauthentic mentions; describes Search Console reporting. |
| [Google: evaluating third-party SEO advice](https://developers.google.com/search/docs/fundamentals/third-party-seo) | Provider guidance. External tools lack access to private ranking systems; verify advice and distinguish predictions from observations. |
| [Google: title links](https://developers.google.com/search/docs/appearance/title-link) and [descriptions](https://developers.google.com/search/docs/appearance/snippet) | Provider guidance. Concise accurate summaries, meaningful distinctions between pages; no fixed character-limit requirement. |
| [Google: contextual links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) | Provider guidance. Descriptive link text, relevant context, and no universal link-count quota. |
| [Microsoft: content for AI-search answers](https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers) | Provider-authored product guidance, not a universal specification. Clear subjects, supported claims, and useful organization. Its suggested formats are options, not mandatory page structures. |
| [Bing: AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) | Provider product guidance. Reported citations are scoped observations, not proof of authority, ranking, recommendation, or business outcome. Recheck current coverage before using a report. |

## Coverage and off-site sources

Checked **2026-12-22**.

| Primary source | Status and use |
| --- | --- |
| [Google: attribution in generative AI features](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality) | Provider documentation. Related searches, grounding, and link selection; important information in text, clear sourcing, accurate dates. Google only. |
| [OpenAI: ChatGPT search](https://help.openai.com/en/articles/9237897-chatgpt-search) | Provider documentation. ChatGPT may rewrite a request into one or more targeted queries and send further ones. Does not describe a selection formula. |
| [Google: spam policies](https://developers.google.com/search/docs/essentials/spam-policies) | Provider policy, updated 2026-11-23. Covers manipulation of generative AI responses, scaled content, link spam including distributed releases, site reputation, and automated queries. |
| [Google: qualifying outbound links](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) | Provider guidance. `sponsored`, `ugc`, and `nofollow`; ordinary links need no qualifier. |
| [Google: canonicalization troubleshooting](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting) | Provider guidance. Canonical is not recommended for syndication partners; blocking indexing of the copy is described as most effective. |
| [W3C: RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/) | W3C Recommendation. Defines the triple as a data structure. Not writing or ranking guidance. |
| [16 CFR 465.4](https://www.law.cornell.edu/cfr/text/16/465.4) and [465.6](https://www.law.cornell.edu/cfr/text/16/465.6) | US regulation. Reviews bought for a particular sentiment; controlled entities presented as independent. Not legal advice or a rule for other jurisdictions. |
| [Seed-distance ranking: US9165040B1](https://patents.google.com/patent/US9165040B1/en) | Patent. Ranking by link distance from seed pages. A patent does not show current use, and it does not describe AI citation sources. |

## Observational and experimental evidence

Checked **2026-12-22**. These inform experiments; none establishes a ranking factor. Reopen the study before quoting a figure.

| Study | Finding used and limit |
| --- | --- |
| [GEO, KDD 2024](https://arxiv.org/abs/2311.09735) | Reported gains of up to 40% in its benchmark, varying by domain. Abstract checked. |
| [C-SEO Bench, 2025](https://arxiv.org/abs/2506.11097) | Found most conversational-SEO rewrites ineffective, often negative, with gains shrinking as more actors adopt them. Abstract checked. |
| [LIVE-GEO, October 2026](https://arxiv.org/abs/2611.01126) | 80 fictional brands on live pages. Part of the aggregate gain survived; most brand-level gains did not. All 80 "Statistics Addition" descriptions were flagged for unsupported numbers. Preprint; products only. |
| [Chen et al., 2025](https://arxiv.org/abs/2509.08919) | Reports a bias toward earned media and large differences between AI services. Abstract checked. |
| [Muck Rack, October 2026](https://media.muckrack.com/documents/What_Is_AI_Reading__Oct_2026.pdf) | Source mix differs by provider and question type; two same-day runs shared 41% to 94% of cited domains. PR-software vendor; its "earned" category includes government, encyclopedic, social, and third-party corporate content. |
| [Ahrefs: ChatGPT fan-out, October 2026](https://ahrefs.com/blog/query-fan-out-chatgpt/) | 14.4% of sampled free, logged-out responses contained fan-out queries, about 1.6 each; brand sites were the main `site:` target among the most-searched sites. SEO-tool vendor; one model and two months. |
| [Ahrefs: citation stability, October 2026](https://ahrefs.com/blog/how-stable-are-ai-citations/) | At least half of citations disappeared by the next day and many returned later; ChatGPT repeated the same searches 26% of the time. Vendor data. |
| Ahrefs mention correlations, [July 2025](https://ahrefs.com/blog/branded-web-mentions-visibility-ai-search/) and [December 2025](https://ahrefs.com/blog/ai-brand-visibility-correlations/) | Correlation only. For ChatGPT, web mentions scored 0.15 across 50 domains in the first and 0.66 to 0.71 across the assistants studied in the second; samples and metrics differ. |
| [BuzzStream, March 2026](https://www.buzzstream.com/blog/news-publications-ai-citations/) | 4 million citations from 3,600 prompts. Releases syndicated through Yahoo/MSN were 0.04% and newswires 0.21% of citations; owned newsrooms were 18% in ChatGPT and about 3% overall. Unlabelled reposts may be missed. |
| [Cifuentes, October 2026](https://thesearchspot.substack.com/p/what-93968-ai-answers-said-about) | Five B2B SaaS clients. Answers citing a vendor's own list omitted that vendor 54.6% of the time, yet named it more often than answers without the citation. The author states that this is association. |

"Semantic content network" follows [Gübür's presentation](https://speakerdeck.com/ktgubur/semantic-content-networks-ranking-websites-on-google-with-semantic-seo); it and "citation seed site" are practitioner terms with no provider definition found. A [Search Engine Land report](https://searchengineland.com/google-ai-overviews-cite-self-serving-listicles-recommend-competitors-480573) on self-promotional lists returned HTTP 403, so its figures are not used.

## Decision-rule update — 2026-12-22

An audit found that the skill checked isolated passages but did not cover fan-out, content networks, outbound links, semantic triples, mentions, seed sources, listicles, or syndication. TOPIC-COVERAGE.md and OFF-SITE.md add them as review procedures. Public skills were read for gaps, mainly [ai-seo](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ai-seo), [claude-seo](https://github.com/AgriciDaniel/claude-seo), and [geo-skills](https://github.com/TheSmokeDev/geo-skills); the distinction between citation and recommendation, consistency of facts across surfaces, and stable prompt sets were adapted and rewritten. Fixed answer lengths, projected percentage gains, and page-per-variant tactics were not adopted because the sources above do not support them.

Trial audits of a portfolio, a documentation page, and fictional product copy on the same date led to clearer reference routing and to checks for dropped conditions, section anchors, relative figures, and owner-controlled sites. These are editorial heuristics.

## Keeping recommendations current

Recheck the relevant source when recommending a platform-specific tactic, citing a measurement feature, or encountering conflicting advice. Prefer current provider documentation for eligibility and controls. Describe experiments and observational studies with engine, population, method, and date; never turn a published percentage into a client's forecast.

Do not infer universal machine limitations from writing advice. A provider's recommendation for clearer prose does not prove that all models misparse a punctuation mark, require a FAQ, or discard context after a fixed number of words.

If browsing or factual evidence is unavailable, complete the editorial review, mark provider behavior or technical assertions as unverified, and request only the evidence needed for a material decision. When updating a rule, update its source, scope, and check date together.
