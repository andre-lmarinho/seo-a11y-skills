# SEO & Accessibility Skills

Three agent skills for reviewing websites: what a site serves to search engines and AI crawlers, what its text claims, and whether people can use it with a keyboard or assistive technology. Each finding comes with evidence, and untested behavior is reported as untested.

| Skill | Use it to |
| --- | --- |
| [technical-seo](skills/technical-seo/SKILL.md) | Find what stops search engines and AI crawlers from reading a page: crawl rules, responses, URLs, metadata, structured data, social cards, `llms.txt`, and Markdown versions. |
| [search-content-review](skills/search-content-review/SKILL.md) | Check whether search-facing text is useful, clear, and supported, which questions the site answers, and how third-party sources present it. |
| [web-accessibility](skills/web-accessibility/SKILL.md) | Find and fix barriers for people who use a keyboard or assistive technology, using WCAG 2.2. |

They work from a repository, a live URL, or both. They do not promise rankings or AI citations, and they do not certify accessibility conformance.

## Try it

After [installing](#install), ask your agent in plain language:

```text
Use technical-seo to check whether search engines and AI crawlers can read
https://example.com. Compare the live responses with this repository.
```

```text
Use search-content-review to map the questions behind "best CRM for clinics".
Show which of our pages answers each one and which need independent sources.
```

```text
Use web-accessibility to test the checkout with the keyboard only.
Fix the barriers you confirm, and list what still needs a screen reader.
```

## Install

Use the Skills CLI to select individual skills, or install the collection as a native plugin. Choose one method for each agent. This avoids duplicate copies.

### Skills CLI

From your project directory:

```sh
npx skills@latest add andre-lmarinho/seo-a11y-skills
```

Choose your agent and the skills you want. To install one skill:

```sh
npx skills@latest add andre-lmarinho/seo-a11y-skills --skill technical-seo
```

Add `--global` to make the selected skills available across projects. The installer lists supported agents and installation destinations. Check for existing skills with the same names before replacing them.

Update installed skills with:

```sh
npx skills@latest update
```

### Claude Code plugin

```sh
claude plugin marketplace add andre-lmarinho/seo-a11y-skills
claude plugin install seo-a11y-skills@andre-lmarinho
```

Update with `claude plugin update seo-a11y-skills@andre-lmarinho`. Claude turns off automatic updates for added marketplaces by default. Enable updates in Claude's plugin settings.

### Codex plugin

```sh
codex plugin marketplace add andre-lmarinho/seo-a11y-skills
codex plugin add seo-a11y-skills@andre-lmarinho
```

Use a client with plugin support. The Skills CLI route also works when the installed client does not provide plugin commands.

## Use a skill

Ask your agent in plain language, or invoke a skill explicitly. For a Skills CLI installation, use `$technical-seo` in Codex or `/technical-seo` in Claude Code. The plugin namespaces its skills: `$seo-a11y-skills:technical-seo` or `/seo-a11y-skills:technical-seo`. Replace `technical-seo` with `search-content-review` or `web-accessibility` when needed.

## AI search topics

The skills treat these as work to examine, with the evidence and limits stated. They do not present them as confirmed ranking factors.

| Topic | Reference |
| --- | --- |
| Query fan-out, semantic content networks, passages, semantic triples, outbound links | [Topic coverage](skills/search-content-review/TOPIC-COVERAGE.md) |
| Non-branded mentions, citation seed sites, third-party listicles, press syndication | [Off-site presence](skills/search-content-review/OFF-SITE.md) |
| Schema optimization, entity stacking | [Structured data and entities](skills/technical-seo/STRUCTURED-DATA.md) |
| Crawler access, AI feature controls, `llms.txt`, Markdown | [Agent discovery](skills/technical-seo/AGENT-DISCOVERY.md) |

## Real cases

These checks use public projects by the same author.

- **A published response.** The [Turistar Markdown route](https://andremarinho.me/projects/turistar/index.md) returns `200` as `text/markdown`, and its `Link` header names the HTML page as canonical (checked on Dec 22, 2026). `technical-seo` reports that as a working route, not as proof of indexing.
- **A measured claim.** The [`typed-svg-sprite` benchmark](https://github.com/andre-lmarinho/typed-svg-sprite/blob/main/README.md#performance-measurements) found 6.45% less gzip JavaScript and 1.73% more first-visit bytes. `search-content-review` keeps both numbers together, so the text does not become a general loading-time claim.
- **An interaction.** This [feature carousel](https://github.com/andre-lmarinho/ui-components-library/blob/main/feature-carousel/script.js) binds clicks to `div` cards and `span` dots, with no keyboard handler. `web-accessibility` flags the barrier in the source and tests it in a browser before describing what people experience.

## Sources

Each skill keeps a source ledger. It lists primary references, their authority and scope, review dates, and reasons to revisit them:

- [Technical SEO sources](skills/technical-seo/SOURCES.md): search-provider documentation, crawler controls, protocols, and discovery proposals.
- [Content review sources](skills/search-content-review/SOURCES.md): Google, Microsoft, and OpenAI guidance, plus dated studies with their limits.
- [Accessibility sources](skills/web-accessibility/SOURCES.md): W3C standards, WAI evaluation guidance, and implementation patterns.

Normative requirements, provider guidance, community proposals, and local review heuristics remain distinct. Update the affected instruction and source record when guidance changes.

## Contribute and release

[AGENTS.md](AGENTS.md) records the repository conventions and checks. [Releasing](docs/releasing.md) explains the automated GitHub release, ZIP packaging, and directory submission steps.

## License

[MIT](LICENSE).
