# Public repository: confidentiality and privacy

This repository is an educational example, not a public record of any individual's job search.

- Never commit real CVs, applications, recruiter correspondence, client details, contracts, internal metrics, scoring sheets, offers, or selection feedback.
- Renaming employers does not safely anonymize real sequences of job titles, dates, and interview stages. The current demonstration uses invented companies, roles, and dates in 2031–2032.
- Keep populated profile files, opportunity runs, SQLite files, dashboard overrides, real process dates, and real generated HTML outside version control.
- Inspect visible pages AND embedded JSON, screenshots, assets, linked datasets, and previous versions before publishing.
- Deleting or updating a file on the current branch does not remove it from Git history, caches or clones.
- Run `python3 scripts/check_public_snapshot.py` before publishing, or enable the pre-push hook once per clone with `git config core.hooksPath .githooks` so it runs on every push. The workflow checks structural mistakes; it does not make legal judgments or replace a review of employer and client agreements.

The framework's real-world calibration belongs in a separate private evidence ledger. Use independent fictional examples for public demos.


## If you already copied the agent

Check that the **copy** contains [the agent's .gitignore](jobs-agent/.gitignore). Older standalone copies can lack this file. Keep the entire folder outside any shared or synced project. Never put real information in a tracked template. If the copy is in Git, check `git status --short` and `git ls-files` locally before sharing anything. Ignore rules have no effect on files already tracked. If a key has been shared, revoke or rotate it promptly and review the affected history and copies.

A private folder limits accidental publication. Data provided to a model or scan provider can still leave the machine. Use minimal, redacted inputs. Review every proposed network destination and command. Keep live evaluations in a separate clean checkout.
