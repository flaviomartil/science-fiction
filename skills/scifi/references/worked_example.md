# Worked Example: The Chrono-Espresso Paradox

## Input Question
"Teams that drink more espresso ship more bug-free commits (r = +0.65, p < 0.001). Should we buy an industrial espresso machine?"

## Output Summary
1. **Hypothesis Kitchen**: `espresso_shots --(adenosine_receptor_blockade_and_alertness)--> bug_free_commits`
   - Dimensional check: `count == count` (consistent).
   - Novelty audit: `NOVELTY CLEAR`.
2. **Confounder Hunter**:
   - Minimal back-door adjustment set: `["deadline_pressure", "sleep_debt"]`.
   - Forbidden collider: `["late_night_slack_pings"]` (conditioning on it re-opens spurious bias).
3. **Confirmatory Run (SHA-256 Preregistered)**:
   - Raw unadjusted slope: `+0.68` (`p < 0.001`) — seductive mirage.
   - Back-door adjusted slope: `~0.00` (`p > 0.40`, 95% CI spans zero).
   - **Null Integrity Guard**: Failing to reject H0 under `MDE = 0.25` is *not* proof that the true causal effect is zero.
