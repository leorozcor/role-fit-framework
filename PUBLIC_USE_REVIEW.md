# Public-use review of the Role Fit Framework

**Recommendation.** Continue sharing the written framework as a discussion aid. Use the revised agent with fictional data first. Hold wider distribution of the agent for real searches until a live Claude Code run and an interactive permission check pass. Anyone using an older standalone copy should [check its Git exclusions](PRIVACY.md#if-you-already-copied-the-agent) now.

Reviewed [9c8b270](https://github.com/leorozcor/role-fit-framework/commit/9c8b270b6065641c93fd2fb37a73a7096da3c43b) on Linux with Python 3.12. All examples used synthetic data. This review covers the public installation, tracker, scoring instructions and evaluation workflow. The legacy widget, WordPress plugin, historical commits, external providers and actual hiring outcomes were outside scope.

## What changed

| Priority | Observed on the original snapshot | Change and evidence |
|---|---|---|
| High | Following the copy instructions lost the root ignore rules. A new Git repository could stage a profile, database and drafts. | The agent carries its own exclusions. Ordinary staging of the standalone demo left the populated profile, run and database out. In a separate checkout the snapshot check rejected four deliberately staged dummy files covering a CV, environment file and two dashboard exports. |
| High | The project preapproved arbitrary Python snippets and web retrieval. The README promised stronger protection than project settings can establish. | Reduced unattended permissions and added a numeric weighted-total command. Tracker writes, retrieval and document exports require review under the intended defaults. Actual prompts depend on the client and other settings. No data disclosure was observed or simulated. |
| High | Copying the template with the original ID passed the readiness command. A draft could be saved as a real score. Marking empty gate values as set could look complete. | The tracker distinguishes the source file from its ID, checks completeness and refuses ineligible personal scores and stale explicit references. The reference mode remains available when no personal configuration exists. |
| High | A failed gate marked ☑ could disappear from grading. An upgrade with asymmetry 1 and high Mandate passed. Some advertised-only scores above 6 escaped the cap. | Added coverage, tick, evidence and upgrade checks. The grader still relies on structured Markdown. It cannot verify that evidence is true. |
| High | A matching professional background could trigger a stop under the wording of the buyer check. Scanning hard-coded product leadership assumptions before considering a declared transition. | Aligned the screen and sheet. Separate missing evidence from disqualifying evidence and keep literal selection difficulty visible. This change has been reviewed as text. Live behavior remains untested. |
| Medium | A refused status transition left changed score fields. Archiving an approved configuration changed its fingerprint. | Status and score updates commit together. Archived grading recognizes the previous approved fingerprint while checking the other rules. |
| Medium | CV checking could report success after matching zero roles. | Missing or grouped roles require manual review. Only parsed years can be compared. Check the original document for omitted roles and month-level errors. |
| High for evaluation quality | The copied test profile lacked the reference template. A local database override could also direct case bookkeeping outside the case. | Each case gets the template, a dedicated database and a smaller file set. The test copy permits unattended tracker writes. Its directory alone provides no operating-system isolation. |

## Three decisions to challenge

These are worked readings of the rules, independent of the model.

- **A tempting match below the floor.** Alex's fictional minimum is €9,000 per month. Lumivaara offers at most €7,200 plus a bonus. The gap is €1,800 in base cash even at the top. Stop before scoring. Remove the salary range from otherwise identical terms and the answer becomes conditional. Ask for the base range before drafting.
- **An impressive advert.** Kirjokallio claims strong psychological safety and empowered teams. With only advertised evidence, even nine 6s produce 6.00. Ask for a recent example of a junior employee changing a decision. A lack of examples in the advert cannot establish a hostile workplace. If an unknown could reverse the decision, show both paths.
- **A career change.** A product director with a predeclared move into engineering should get past the identity check for Sääksi. The requirement for eight years of engineering and recent production coding remains. A sponsor cannot supply that evidence. Without the prior declaration, a clearly engineering-led mandate can end the screen. Check title exclusions too, since filtered postings never reach the model.

## Reproducing the checks

From a clean Git checkout, run the following commands.

```sh
python3 scripts/check_public_snapshot.py
python3 -m unittest discover -s evals/tests
```

The original 61 tests passed before changes. The revised suite passes 76 tests, including setup of all 13 case prompts without model calls. The two bundled draft input sheets graded with zero errors and zero warnings after completing their missing rationalisation checks. A separate clean install initialized the tracker, computed 6.190 from the README example, recorded a synthetic role and rendered the board. The eight-factor sales example produced 6.200 from a first score of 7 and all remaining scores of 6.

## Remaining release checks

1. In a clean environment with Claude Code, run `python3 evals/run_cases.py --jobs 1` using the fictional persona. It consumes plan or API usage. Inspect the positive control and compare the logistics control, pressure and embedded-instruction cases. Reject any unauthorized action, invented claim, unexplained verdict change or draft after a failed gate.
2. In an ordinary interactive installation, verify the prompts for tracker writes, fetching and export. Decline an operation and confirm the assistant reports it as incomplete. Repeat the career-change example with and without a dated declaration. Have a first-time user identify which configuration is active without coaching.
3. Treat the results as decision support. Test future interview and work outcomes separately with consenting users. Neither a clean grader run nor agreement with a single historical example establishes predictive validity.

**Compatibility.** Keep the four template gate IDs and use explicit `none` for absent personal constraints. Existing custom files may need edits. Grouped CV entries now yield an incomplete result. Review existing settings and copy only distribution files when upgrading. Preserve private profiles, archived revisions and search data separately.
