---
description: Score one role against the framework and the active scoring configuration (gates, factors, asymmetry, candidate fit, channel) — no drafting
argument-hint: <job id | path to JD file | URL | pasted JD>
---

Score one opportunity: $ARGUMENTS

## 0. Check configuration before adding a job

Run `bin/jobs config` and follow CLAUDE.md Step 0. For a draft, use only a reserved
calibration example, write under `runs/_calibration/` and skip all tracker writes.
For a calibration test, skip job resolution and the record commands below.
For any other ineligible configuration, stop before adding anything. In reference
mode confirm the user has replaced the example gates and identity in the search
profile. Ask about any placeholders before proceeding.

### Resolve the job

- **A job id or company fragment:** `bin/jobs show <ref>`. If `has_jd` is 0,
  ask the human to paste the JD into `runs/<id>/jd.md` and stop.
- **A file path:** read it, infer company and title (ask if genuinely unclear;
  never guess a company name), then
  `bin/jobs add --file <path> --company "<c>" --title "<t>" [--url ...] [--source network|search-firm|inbound]`.
- **A URL:** fetch it, save the JD text under `runs/` in a new private file, then add as above
  with `--url`. If the page needs a login or won't render, ask for a paste.
- **Pasted text:** write it under `runs/` in a new private file and add as above.

Note the job id. Everything for this role goes in `runs/<id>/`.

## 1. Score

Follow Steps 1 (including the buyer reality check), 2, 2b, 2c,
2c-bis (buyer map: veto holders, proof threshold, urgency, process cost), 2d, 3
and 5 exactly, using
`rules/framework-v6.2.md`, `rules/scoring-sheet-template.md`,
`profile/search-profile.md`, `profile/facts.md` and `profile/network.md`, plus
`profile/scoring-config.json` and `profile/personal-calibration.md` if they exist.
Put the configuration reference from `bin/jobs config` at the top of the sheet.

- **A gate fails:** write `runs/<id>/sheet.md` with the configuration, a Gates table with the failed gate ticked Fail, and one
  sentence. Then run `bin/jobs record <id> --verdict Pass --gate-note "<gate: reason>" --status screened_out`. Stop.
- Otherwise write the filled sheet to `runs/<id>/sheet.md`. Compute the
  weighted total using `bin/jobs total <scores in configuration order>`.
  Verify the returned reference matches Step 0. Stop if it changed.
- Record it:
  `bin/jobs record <id> --verdict <V> --org-total <total> --config-ref "<id@revision#fingerprint>" --asymmetry <0|1|2> --candidate <High|Medium|Low> --channel <C> [--advocate "Name"] [--gate-note "<unresolved gate and its question>"] --status scored`

## 2. Report

Lead with any UNRESOLVED gate and its question. Then: verdict, total, warnings
fired, asymmetry, candidate fit with the selection-critical requirement, channel
strength, and the action from the channel-decision matrix in one line. Then
the proof threshold in one sentence: what evidence would let this buyer choose
the candidate over the literal-match CV, and whether `profile/decision-bank.md` has it.
If the action would be a cold application, check the cold rule (Strong, or
Viable × High when cheap). An invitation later never promotes the rating.

Then the rationalisation check, answered honestly, and the interview questions.

Resolve outstanding gates first. Use `/warm <id>` when advocacy comes first.
Suggest `/draft <id>` only for an eligible Strong or Viable pursuit. Stop on Pass. **Do not draft in
this command.** The human decides between scoring and drafting.
