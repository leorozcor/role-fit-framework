# Role fit framework

*By Luis Orozco, a product leader in Helsinki who also works as a fractional, interim and advisory product lead. [Work with the author](#work-with-the-author).*

**Authorship and attribution.** The role-fit framework, leadership notebook and hiring guidance are original work by Luis Orozco.

The job-search agent builds on [Mattijs Kersten's jobs-dashboard](https://github.com/mattijskersten/jobs-dashboard) (MIT licence). Its pipeline architecture, SQLite job tracker, status lifecycle and portions of `jobs-agent/bin/jobs` are adapted from that project. The scoring framework, decision rules and evaluations were developed separately for this project.

See [Third-party notices](THIRD_PARTY_NOTICES.md) for the original copyright and licence.

A decision tool for senior job searches, and the thinking behind it. It tries to answer three separate questions about any role, and to keep them separate:

1. **Would I thrive there?** Organizational fit: four gates, then nine weighted factors.
2. **Would I create unusual value once hired?** Asymmetric fit: rarity × relevance × deployability.
3. **Will they pick me?** Candidate fit: scored on literal evidence, not on how good the analogy sounds.

Folding these into one number corrupts all three. Most of the framework exists to stop that from happening.

A fourth judgment sits outside the scoring: **is this offer worth taking?** The offer-acceptance test is a separate instrument, with minimum terms written before any offer exists. The four run in a fixed order (framework section 0b) and none revises another: being wanted never makes an organization better.

## Make this framework yours

The framework was calibrated for its author: their values, circumstances, profession and the level of role they look for. The decision architecture (gates, three separate fits, the buyer map, offer acceptance) transfers to anyone; the calibration should not be inherited. [`framework/personalisation.md`](framework/personalisation.md) is a ten-area interview, usable with any capable AI assistant through [`prompts/personalise-framework.md`](prompts/personalise-framework.md), that builds your own: gates, factor definitions, weights, warning rules and a selection model, for a product manager, a salesperson, a marketer or anyone else.

**Status:** the agent reads your configuration (`jobs-agent/profile/scoring-config.json`) once it is approved: `bin/jobs config` shows what is active, `/score` uses its gates, factors, weights and warning rules, every recorded score names the configuration revision that produced it, and the graders check sheets against the revision they name. With no configuration, the original defaults apply. The factor definitions and interview probes in the framework are still written for product leadership; your calibration holds your own meanings for them. A configuration that works mechanically has not been shown to predict anything for you.

## What's here

| Path | What it is |
|---|---|
| [`framework/framework.md`](framework/framework.md) | The framework (v6.2): principles, gates, the asymmetry lens, candidate fit, nine factors with diagnostics and interview probes, fear diagnostic, evidence rules, verdicts, and an anonymized calibration appendix. |
| [`framework/scoring-sheet.md`](framework/scoring-sheet.md) | One-page sheet for scoring a role. Fill it in before re-reading the framework. |
| [`framework/personalisation.md`](framework/personalisation.md) | Make the framework yours: the ten-area calibration interview, its invariants and how answers become a scoring configuration. |
| [`prompts/personalise-framework.md`](prompts/personalise-framework.md) | Ready-to-use prompt for running that interview with an AI assistant. |
| [`framework/offer-acceptance.md`](framework/offer-acceptance.md) | The offer-acceptance test: compensation, authority, sustainability, career capital, reversibility, and the cost of saying yes. |
| [`hiring/judging-interim-product-leaders.md`](hiring/judging-interim-product-leaders.md) | The same logic turned around, for founders, CEOs and investors: how to judge a fractional or interim product leader. |
| [`notebook/leadership-philosophy.md`](notebook/leadership-philosophy.md) | The explanatory side: cognitive ecology, fear and the centralization of judgment, urgency displacement, requisite variety, the profit formula, AI and the moving bottleneck. Ideas live here if they help thinking; they move into the framework only if they improve prediction. |
| [`jobs-agent/`](jobs-agent/) | A Claude Code agent that scores a job description against the framework and, only if it passes, drafts application material from a verified fact base without inventing anything. Profile files are templates. |
| [`jobs-agent/dashboard/`](jobs-agent/dashboard/) | A one-page dashboard of the search built from the tracker: a funnel counted by recruitment cycle and selection round, roles grouped by outcome, and a timeline. Ships with made-up roles, a synthetic 2031–2032 timeline, and recognizable employers from Star Wars, Star Trek and The Expanse, plus a [preview](jobs-agent/dashboard/sample/preview.html). |
| [`evals/`](evals/) | Evaluations of the agent: rule-based graders with their own tests, behavioural cases run against the live agent (paired prompt-injection and pressure cases, a positive control), run-to-run variance, calibration against real outcomes, forecast scoring, and a human-review loop for the graders. The cases run against a fictional candidate in [`evals/persona/`](evals/persona/). |
| [`tools/job-scorer.jsx`](tools/job-scorer.jsx) | An earlier React scoring widget. Uses older factor weights than v6.2. |
| [`tools/chiva-x-posts/`](tools/chiva-x-posts/) | Unrelated side project: a WordPress plugin that shows recent X posts using the X API v2. |

## Using the agent

**Start with fictional data.** The [public-use review](PUBLIC_USE_REVIEW.md) covers the checks and remaining limits. The tracker needs Python 3.10+ and the agent commands need Claude Code. The [paper scoring sheet](framework/scoring-sheet.md) works on its own.

1. Copy the whole `jobs-agent/` folder to a new private location outside the public checkout. Include both `.gitignore` and `.claude/`. From the repository root on macOS or Linux, use the commands below with a new destination. Keep the public checkout for reference.
2. Run the following smoke test. The last line should name the reference configuration and give **6.190**. If the executable bit was lost when unzipping, run `chmod +x bin/jobs` in the copy first.

```sh
cp -R jobs-agent "$HOME/role-fit-private"
cd "$HOME/role-fit-private"
ls -a
bin/jobs init
bin/jobs config --check
bin/jobs total 7 6 6 6 6 6 6 6 6
```

3. In the private `profile/`, copy each of `facts.template.md`, `network.template.md`, `decision-bank.template.md` and `search-profile.template.md` to a new file without `.template` in its name. Replace example content. Keep templates blank. To try the fictional user first, copy the four Markdown files in [evals/persona](evals/persona/) instead and use a separate fresh installation for real data.
4. Either use the reference weights with your own search profile or complete the [personalisation interview](framework/personalisation.md). Save its three outputs in the private profile. Run `bin/jobs config --check` again and check the printed source and weights. Reference mode means **the author's weights**. The command cannot verify the facts or values you wrote in Markdown.
5. Review the [permissions](jobs-agent/.claude/settings.json) and [privacy notes](PRIVACY.md) before opening just the private folder in Claude Code. Model inputs can include job descriptions, contacts and profile data. Review your provider settings and redact confidential material. Keep approvals enabled for writes to the tracker, network calls and exports.
6. Only for `/scan`, copy `profile/scan.template.json` to `profile/scan.json` and replace the example countries, job titles, exclusions and watchlist. Personalisation does not rewrite these filters. For JobsPipe, put `JOBSPIPE_API_KEY=...` in the private folder's `.env`. Review the queries before spending credits.

| Command | What it does |
|---|---|
| `/score <file, URL or pasted JD>` | Gates, configured factors, asymmetry, candidate fit and channel. Writes a sheet; never drafts. |
| `/draft <id>` | Application material for a Strong or Viable role, from the fact base only, with a list of every requirement the facts don't support. |
| `/warm <id>` | The warm path from `network.md`, drafted as an ask plus a paragraph the contact can forward. |
| `/outcome <id> <outcome>` | Records what happened and applies the outcome-update rule. |
| `/scan` | A narrow JobsPipe search (which includes LinkedIn's public postings), any RSS feeds you list, and a watchlist of companies polled through their public job-board endpoints (Greenhouse, Lever, Ashby, Recruitee, Personio, Teamtailor), screened cheaply. A radar for companies worth a warm approach, not a cold-application funnel. Job boards whose terms forbid scraping, such as LinkedIn and Duunitori, are not scraped. |
| `/board` | The board and what needs attention. |

To check the agent itself, see [`evals/`](evals/README.md): `python3 -m unittest discover -s evals/tests` tests the graders, `python3 evals/run_offline.py` grades your saved sheets and drafts, and `python3 evals/run_cases.py` runs the agent on fixed cases.

Before sending anything, `bin/jobs cvcheck <cv>` compares recognized role years with the fact base. Manually check omitted and grouped roles, dates and employers. When a process ends, `bin/jobs record <id> --reason <r>` tags why (literal requirement, archetype, level, veto, no real buyer and so on), and the board tallies the reasons, so the selection model can be tested rather than only explain the past.

`bin/jobs` is a small standard-library Python tracker (SQLite) that does the bookkeeping; the model does the judgment and records it there. The agent is instructed to draft only. Project permissions reduce automatic approvals. They cannot guarantee isolation or prevent every action through other tools. Only you should submit applications or send messages.

## Status and honesty notes

- The calibration behind this framework is a small sample from one person's search. The selection findings are working heuristics, not laws: in a first full tagging, nearly half the rejection reasons were unknown.
- After the October 2026 revision the framework is frozen for a few months, to see whether it predicts outcomes rather than explaining them afterwards.
- Organizational fit has not been validated as a predictor of thriving. It has been validated, repeatedly, as *not* a predictor of being hired, which is why candidate fit exists.
- Private calibration records, company-specific interview evidence, client information and real dashboard exports must stay outside this repository. The public framework contains general decision rules only. The public sample uses fictional roles and dates paired with familiar **in-universe organizations** (Star Wars, Star Trek and The Expanse); **renaming real employers is not sufficient anonymization**.

## Licence

The writing (framework, notebook, agent instructions and rules) is [CC BY 4.0](LICENSE): use and adapt it freely, with attribution. The code, `jobs-agent/bin/`, `jobs-agent/.claude/`, `evals/` and `tools/job-scorer.jsx`, is [MIT](LICENSE-CODE). Portions of `jobs-agent/` are adapted from Mattijs Kersten's jobs-dashboard, also MIT; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The WordPress plugin in `tools/chiva-x-posts/` is GPL-2.0-or-later.

## Work with the author

Luis Orozco, Helsinki. Product leader for marketplaces, trust and B2B SaaS, available for fractional, interim and advisory product leadership, as well as permanent roles. If your company needs product direction, a product operating model, or someone to steady a product organisation through a transition, get in touch: [LinkedIn](https://www.linkedin.com/in/orozco) or leorozcor@gmail.com.

Writing at [chivacongelado.com](https://chivacongelado.com).
