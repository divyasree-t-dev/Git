# Retail Pricing Engine

A small Python pricing engine for applying optional retail discount rules. The sample project is a practice starter for the Set 3 Git collaboration assignment.

## Features
- Apply an active percentage discount.
- Leave prices unchanged when no rule or an inactive rule is supplied.
- Validate discount percentages and input prices.
- Round the final price to two decimal places.

## Project structure
```text
pricing/
  __init__.py
  engine.py
tests/
  test_engine.py
docs/
  pull_request_review_checklist.md
  conflict_resolution_notes.md
  bisect_log.md
  strategy_recommendation.md
```

## Run tests
Requires Python 3.10 or later.

```bash
python -m unittest discover -s tests -v
```

## Set 3 Git tasks
1. Fork the trainer-supplied repository on GitHub/GitLab and clone your fork.
2. Add the supplied repository as `upstream`, fetch it, and sync your fork.
3. Create `feature/festive-discount`, commit changes in small steps, push, and open a pull request.
4. Review a peer's actual pull request using `docs/pull_request_review_checklist.md`.
5. Reproduce and resolve the three-file conflict using the actual two pull requests/branches.
6. Demonstrate `git stash`, `git cherry-pick`, and `git bisect` using the provided or trainer-supplied commit history.
7. Record actual commands, commit hashes, review outcomes, and logs in `docs/`.

> This starter code does not contain a pre-existing faulty commit history or another student's pull request. Do not invent a peer review, pull-request link, bisect result, or conflict-resolution evidence. Complete those tasks against the trainer-supplied repository and record the real results.
