# Presence in third-party sources

Read when the task asks why assistants cite or recommend others, or names non-branded or unlinked mentions, citation seed sites, third-party listicles, digital PR, or press syndication. Source status and study limits are in [SOURCES.md](SOURCES.md).

Planning is in scope; contact is not. Do not pitch, post, submit, buy, or edit third-party pages without explicit authorization for that action.

## Establish the baseline

Separate outcomes that need different work:

| Outcome | Question |
| --- | --- |
| Cited | Is one of the site's pages linked as a source? |
| Mentioned | Is the brand named in the answer? |
| Recommended | Is it presented as a suitable option, and for whom? |
| Described correctly | Are the facts and limitations right? |

A page can be cited while the answer recommends someone else. Build a stable set of prompts from real customer language and keep two groups: **branded** ("is Acme reliable?") and **non-branded** ("how do small clinics handle X?"). Record product, mode, locale, date, prompt, answer, and cited URLs. Repeat runs and report rates by product with sample size; sources can change heavily between identical prompts. Stop when more runs no longer change which sources recur or which action follows; if they keep changing, report the result as unstable. For Google, use Search Console's generative AI reporting where available. Do not scrape results: automated queries without permission violate Google's policies. Run Google checks by hand or through a permitted tool; an agent's built-in search tool is suitable for a few lookups, but its results are not Google rankings or AI answers.

If the site's own facts are wrong, unclear, or inaccessible, fix those first.

## Citation seed sites

Here "seed sites" means the third-party sources that recur when assistants answer the category's questions. It is a working list from a sample. It is not evidence of a provider's trusted list, and it differs from the seed pages in link-analysis patents.

1. Collect cited URLs from the non-branded runs. Group by page and domain, then by product and question type. Keep products separate; their source mixes differ.
2. Open the recurring pages. Record type (editorial, review platform, association, government, forum, video, vendor), date, inclusion criteria, whether the brand appears, and whether what it says is correct.
3. Choose by relevance to the buyer, editorial independence, a legitimate route to inclusion, and recurrence. A famous domain that never appears for these questions is a weak target; a small trade publication may be a strong one.
4. Assign an action: correct an error, complete an owned profile, offer evidence to an editor, participate as a disclosed expert, or leave alone.

Without assistant access, build a provisional list from current search results and label it as unobserved. Without either, name no sites: give the collection method and selection criteria instead of recalling plausible domains.

## Non-branded mentions

Clarify which meaning the user intends, and cover both if unclear:

- **Mentions in non-branded contexts:** the brand appears in material about the problem or category, where the reader was not searching for it.
- **Unlinked mentions:** the brand is named without a link.

Look for contexts where the brand has something to contribute: original data, a documented case, expert explanation, a tool, or a useful integration. The mention should make clear who the brand is, what it does, and for whom. Video, podcast, community, and event content counts when the audience uses it.

For an unlinked mention, first check accuracy. Request a link only when it helps that page's reader; the mention can stand without one. Studies find correlations between web mentions and AI visibility, but well-known brands attract both, and the published ChatGPT correlations disagree sharply. Do not forecast a lift from a mention count.

Google says that seeking inauthentic mentions is less helpful than it may seem. Reject undisclosed promotion, sock-puppet accounts, bought reviews, and mass comments.

## Third-party listicles

Evaluate each list before pursuing it: who wrote it, whether it was tested, how items are chosen and ordered, payment or affiliate terms, update date, and whether the brand fits.

- **Included correctly:** leave it, or offer materially changed facts.
- **Included incorrectly:** send the correction with a source.
- **Absent and qualified:** offer what the editor needs to judge: access, specifications, pricing, limits, a customer who agreed to talk. State the best-fit use case, including when a competitor fits better.
- **Absent and not qualified, or inclusion only by undisclosed payment:** skip it. A paid placement must be disclosed and its links qualified as sponsored; count it as advertising, not independent validation.

For a list on the client's **own** site, state the ownership beside the ranking, publish criteria applied equally, describe competitors accurately, and do not call it independent. In the US, FTC rules prohibit misrepresenting a review site or entity the business controls as independent; check local law elsewhere. Observational data associates such lists with both more naming of the publisher and frequent citations that leave the publisher out, so do not promise a recommendation. Do not mass-produce "best X for Y" variants. If there are no real criteria or no checked competitor facts, recommend unpublishing the list rather than relabelling it; a disclosed comparison can replace it once the facts are checked.

## Press releases and syndication

Decide whether there is news: would someone outside the company use this information? A launch or partnership does not qualify by its type alone. If not, publish an ordinary page or do nothing.

1. Publish the full version on an owned newsroom page with date, named source, evidence, definitions, and contact. Keep it available and correct it when facts change.
2. Offer the story to relevant editors with the underlying evidence. Original reporting and a copy of the release are different outcomes; report them separately.
3. Use a wire when it serves disclosure, reach to journalists, or a specific outlet, not for link volume. Qualify links in the distributed copies as `nofollow` or `sponsored`; the owned newsroom page can link normally. Optimized anchors in distributed releases are a Google link-spam example.
4. For syndicated **articles**, agree in advance on attribution, a link to the original, updates, and indexing. Google does not recommend a cross-site canonical for syndication; it says the most effective solution is for partners to block indexing of the copy.
5. Count unique editorial pieces, not copies. Check that destination pages exist, are accessible, and identify the source.

The studies checked found syndicated releases to be a very small share of AI citations. Owned newsroom pages did better in ChatGPT in one of them. That supports the order above, not a rule for every product or market.

## Return a plan

For each opportunity give the question it serves, source URL, observed evidence, current state of the brand there, proposed contribution, relationship or disclosure, owner, and how to recheck it. Before a baseline exists, return the prompts, collection method, selection criteria, and corrections already evident; leave unobserved fields out. Prioritize corrections, then relevant independent coverage, then distribution. Rerun the same prompts later and compare with prompts where nothing changed; a difference after outreach is an association unless the test can rule out other causes.
