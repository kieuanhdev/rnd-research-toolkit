---
description: Check (and optionally set up) the environment for the research toolkit
argument-hint: [fix]
---
Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/tech-research/scripts/doctor.py` and summarize, in the user's language, which items are missing.

If $ARGUMENTS is `fix`, or the user wants the missing parts installed: run doctor.py **without `--yes`** to get the list of commands, show that list to the user, and only after they clearly agree run it again with `--fix --yes`. Logins (`notebooklm login`, `gh auth login`) are always done by the user.
