# Git Bisect Investigation Log

**Bug description:**  
**Expected price calculation:**  
**Actual incorrect price calculation:**  
**Known good commit:**  
**Known bad commit:**  
**First bad commit identified by bisect:**  

## Commands and observations
Record the actual output/commit hash for each step:

```bash
git status
git log --oneline --all --decorate
git bisect start
git bisect bad <known-bad-commit>
git bisect good <known-good-commit>
# Run the relevant test or reproduce the pricing bug at each checkout.
git bisect good
git bisect bad
# Repeat until Git identifies the first bad commit.
git bisect log
git bisect reset
```

## Finding
- First bad commit:
- Commit message:
- Root cause:
- Test or reproduction used:

## Porting the fix
Record the actual commit selected for porting and destination branch:

```bash
git switch <target-branch>
git cherry-pick <fix-commit-hash>
```

**Cherry-pick result / commit hash:**  

> The commands above are a workflow template. Replace placeholders and record real bisect output. `git bisect` identifies the first bad commit; cherry-pick ports a selected commit to another branch.
