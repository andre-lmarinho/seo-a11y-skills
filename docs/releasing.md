# Releasing

The GitHub repository serves the skill files and the plugin marketplace. A release also produces a ZIP for versioned downloads and directory submissions. Both use the same `skills/` source tree.

## Publish a GitHub release

Each push to `main` compares the version in `plugin.json` with the published tags. A push without a version bump publishes nothing.

1. Update both manifests on a branch: `python3 scripts/package.py version 0.2.0`.
2. Open a pull request, such as `chore: release version 0.2.0`, and merge it into `main`.
3. **Release** runs the full check, builds the ZIP, tags the merged commit, uploads the ZIP and `SHA256SUMS` to a draft, and publishes the GitHub Release.

The portable `plugin.json` is the version source. The workflow rejects a version older than the latest tag. It pushes a tag but never commits to `main`, so `main` can require pull requests and checks. No npm account or third-party registry token is required.

If a release fails, open the failed run in GitHub Actions and rerun its failed jobs. A retry is safe while the tag points to the same commit. If `main` has moved on, a new run treats that tag as published and skips it, so rerun the original run instead. Do not move published tags.

## Build locally

Run these commands from the repository checkout. Build the current version without changing files:

```sh
python3 scripts/package.py build --output /tmp/seo-a11y-skills.zip
```

The full checks need the tools listed in `scripts/requirements.txt` and Claude Code; the build and operational smoke check use Python's standard library:

```sh
curl --fail --silent --show-error --location \
  https://agent-plugins.org/schemas/1.0.0/plugin.schema.json \
  --output /tmp/agent-plugin.schema.json
python3 scripts/check.py --schema /tmp/agent-plugin.schema.json
python3 scripts/test_package.py
scripts/release-guard_test.sh
```

The CI workflow installs the validation tools and runs the same checks. A ZIP validates packaging; it does not establish that every skill makes the right decision on every task.

## How updates reach users

| Channel | Distribution and updates |
| --- | --- |
| Skills CLI | Installs directly from GitHub. Users run `npx skills@latest update` to update installed skills. |
| Own plugin marketplace | Users add `andre-lmarinho/seo-a11y-skills` and install `seo-a11y-skills@andre-lmarinho`. Claude checks the plugin version for updates; auto-update for an added marketplace is opt-in. Other clients manage refresh according to their own behavior. |
| skills.sh directory | The Skills CLI reports genuine public-repository installs through its telemetry. A compatible repository does not guarantee directory indexing or a particular listing date. Do not generate fake installs in CI. |
| Public ChatGPT/Codex directory | Upload the release ZIP using a verified developer identity, resolve the portal checks, submit for review, and publish the approved version. Changes to skills or package metadata require a new ZIP. |
| Anthropic directory | Submit through Anthropic's developer portal with an eligible account and complete its review. This is separate from adding a GitHub marketplace and from `claude-plugins-official`. |

The GitHub workflow automates the repository release and ZIP. It does not claim an official-directory listing or automate account verification and review decisions.

## Anthropic directory listing

The directory shows the README as the listing description and takes the name, short description, and version from `.claude-plugin/plugin.json`. `displayName` lives only there because the portable schema does not allow it.

The plugin was named `andre-marinho-skills` through 0.2.0. The `renames` entry in `.claude-plugin/marketplace.json` migrates existing Claude installs, so keep it. Treat the current name as permanent once the directory lists it.

The icon is `.claude-plugin/icon.png`. The portal may import it only on the first save or submission, so settle it before opening a submission. Check the plugin before submitting:

```sh
claude plugin validate . --profile directory --strict
```

This runs part of the directory's checks. The portal's **Validate** step runs all of them, and a security scan follows the submission.

## Primary references

Checked 2026-10-15; the Claude publishing and directory pages were checked 2026-12-22. Recheck the relevant source when changing a manifest, installation route, update behavior, or submission process.

- [Agent Plugins specification](https://agent-plugins.org/) and [manifest schema 1.0.0](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json): portable package format.
- [OpenAI packaging](https://developers.openai.com/plugins/build/plugins): portable manifests, skill discovery, compatible marketplaces, and client-specific behavior.
- [OpenAI submission](https://developers.openai.com/plugins/deploy/submission): identity, ZIP upload, checks, review, and package updates.
- [Claude plugin reference](https://code.claude.com/docs/en/plugins-reference) and [marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference): compatibility manifests and source paths.
- [Claude publishing](https://code.claude.com/docs/en/plugins/publish): marketplace distribution, versioned updates, auto-update settings, and directory submission.
- [Anthropic directory checklist](https://claude.com/docs/plugins/pre-submission-checklist) and [submission steps](https://claude.com/docs/plugins/submit): listing fields, blocking checks, and review.
- [Skills CLI](https://github.com/vercel-labs/skills) and [skills.sh documentation](https://skills.sh/docs): discovery, installation, updates, and directory behavior.
