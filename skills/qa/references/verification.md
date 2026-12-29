# Choose tests that can change the decision

Select relevant checks only. Work in permitted environments. Record the version, relevant inputs, action, expected result, failure signal and actual observation. Keep personal data, credentials and private paths out of public evidence.

## Software, services and automation

- Run the real entry point. Inspect durable state, reads and downstream effects, including after retries. Reproduce defects before changing code when possible.
- Test boundary values on both sides, missing data, roles, repeated input, concurrency, timeouts and recovery. In a test environment, simulate a lost response after a successful save. A retry should leave exactly one intended record.
- Compare latency distributions, errors and resource use under matched workloads. Test migrations and rollback on copies. Keep actionable failure commands and environment details.

## Interfaces, sites and games

- Complete a first visit without shortcuts. Try cancellation, back, refresh, repeated input, interrupted sessions and corrections. Check that visible and stored state agree.
- Exercise relevant screen sizes, zoom, orientation, keyboard, touch, focus, readability, accessibility and latency. Include loading, empty, long content, errors and different roles. Name emulator limits.
- Play from entry to win or loss and restart. Inspect controls, collisions, feedback, frame pacing, pause and resume.

## Visuals and motion

- Compare composition, scale, hierarchy, materials, light and motion against appropriate references at similar sizes. Inspect the whole render, then zoom into edges, contacts, background, text, seams and occlusion.
- Watch motion at normal speed and inspect frames for flicker, drift, clipping, inertia, shadows, cuts and loop seams. Differences between frames can guide inspection. Disclose sampling and coverage.
- Iterate on previews, then open the delivered export. Check size, aspect, clarity, color, compression, duration and sync where relevant.

## Data, experiments and research

- Trace decisive numbers to raw records. Check units, time windows, missing and repeated IDs, joins, exclusions, sample selection and denominators. Hand-check a small example and recompute independently.
- Test sensitivity to outliers, grouping, definitions, confounders and multiple comparisons. Check weighting, controls, sample size, statistical uncertainty and representativeness. Bound causal claims and generalization. Preserve unfavorable results.
- For an exactly-once claim, compare recipient counts against the intended roster. Totals cannot distinguish a duplicate paired with an omission. Missing IDs alone do not prove a delivery failure.

## Strategy, decisions and backtests

- Specify the objective, baseline, alternatives, costs, tolerable loss, failure conditions and exit. Use historical cases, holdouts, stress scenarios and sensitivity tests to identify where conclusions reverse.
- For time series, reconstruct information available at decision time. Check leakage, timestamps, survivorship, revised signals and overlap. Record trials, selection rules and reused data. Resampling seen data cannot supply fresh observations.
- For trading studies, check net results after fees, spread, slippage, funding, latency, partial fills, liquidity, margin and shared capital. Compare baselines, ablations, drawdown, tail losses, concentration and regimes. Distinguish exploration, holdouts, simulation and real execution. Research grants no live trading authority.

## Documents and proposals

- Read end to end as the intended recipient. Attempt the next action using only the artifact. Check facts, primary quotations, dates, diagrams, totals, structure, terminology, counterevidence and unsupported claims.
- Verify ownership, dependencies, sequence, budget, resources and contingency plans. Open the final format to inspect layout, pagination, text, attachments and links. State what plain-text access cannot establish.

## Skills and other work

- Test discovery and loading from a clean context. Compare a saved baseline to the candidate on realistic prompts, then try unseen cases. Include ambiguity, forbidden actions, strict output and misleading input. Inspect results and side effects separately from structural validation.
- For other work, exercise a real user outcome, a counterexample and an independent check. At domain boundaries verify the actual handoff, such as a correct data table exported to a misleading chart.
