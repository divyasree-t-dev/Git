# Branching Strategy Recommendation

## Recommendation: Trunk-Based Development

For a retail technology team shipping weekly price-rule changes while keeping the main branch deployable, trunk-based development is the better fit, provided the team uses strong automated checks and short-lived feature branches.

### Comparison

| Area | GitFlow | Trunk-based development |
|---|---|---|
| Branch lifetime | Multiple long-lived branches plus release/hotfix branches | Short-lived feature branches and one shared trunk |
| Integration | Features may integrate later | Small changes integrate frequently |
| Release approach | Structured release branch process | Release from a continuously validated main branch |
| Coordination overhead | Higher | Lower when automation is mature |

### Three reasons
1. **Frequent integration:** Small, short-lived branches reduce long-running divergence and make pricing changes easier to integrate.
2. **Deployable main branch:** Pull-request review, automated tests, and required status checks help protect `main` before changes are merged.
3. **Weekly release cadence:** Smaller batches make it easier to validate, release, and roll back individual price-rule changes without maintaining a separate release branch for every weekly cycle.

### Required safeguards
- Protect `main` and require pull-request reviews.
- Run unit, integration, and pricing regression tests before merge.
- Use feature flags or configuration controls for incomplete rules.
- Keep changes small and provide a clear rollback path.

### Conclusion
Trunk-based development is recommended because it supports frequent, low-risk integration and a continuously deployable main branch. If the team cannot maintain reliable automated testing and review gates, it should strengthen those controls before adopting this approach.
