# Healthcare Reporting Repository

## Overview
A small Python reporting codebase for generating a monthly hospital discharge summary. The sample records in tests are fictional and contain no real patient information.

## Features
- Represent discharge records with basic validation.
- Generate monthly discharge totals.
- Calculate average length of stay.
- Summarize discharge outcomes and department totals.
- Exclude records outside the requested month.

## Project structure
```text
healthcare/
  __init__.py
  discharge.py
  monthly_report.py
tests/
  test_monthly_report.py
docs/
  conflict_resolution_notes.md
  branching_strategy.md
  release_notes.md
```

## Run tests
Requires Python 3.9 or later.

```bash
python -m unittest discover -s tests -v
```

## Git workflow assignment
This repository is intended for practicing a release-focused workflow:
1. Clone the supplied starter repository (if your trainer provided a URL).
2. Create `develop`, then `feature/monthly-discharge-summary`.
3. Use conventional commit messages such as `feat: add monthly discharge summary`.
4. Amend a commit message before pushing.
5. Rebase the feature branch on the latest `develop`.
6. Demonstrate merge-commit and fast-forward integration in separate practice branches or runs.
7. Simulate and resolve conflicts in three files, documenting each decision.
8. Tag the release `v1.0.0`.
9. Undo a faulty shared-branch commit using `git revert`, not `git reset`.

> Important: The Git operations above must be performed in your own repository. Do not claim that a merge, rebase, conflict, or tag was completed until you have actually performed and verified it.
