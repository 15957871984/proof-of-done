[简体中文](README.zh-CN.md) · [Try the exercise](evals/README.md) · [Read the skill](skills/qa/SKILL.md) · [MIT](LICENSE)

![Proof of Done. 80 deliveries reached 79 people. One person received two and another received none.](docs/cover.svg)

# Proof of Done

**Type `$qa` to make your agent check whether the work actually meets the request.** It tests the claim, looks for a counterexample, and tells you what the evidence can support.

> **You** · Everyone on the roster should get exactly one email. Check the receipts. Don't resend.
>
> **$qa · FAIL** · All 80 deliveries succeeded, but only 79 people received one or more. R17 received two. R63 received none. No messages were sent during the review.

Remove the recipient IDs and the correct verdict changes to **UNVERIFIED**. You can [try both cases](evals/README.md) with synthetic records and a local answer checker.

## Install in Codex

Paste this into Codex to install the pinned release.

```text
$skill-installer install https://github.com/15957871984/proof-of-done/tree/v1.0.0/skills/qa
```

Or download [qa.zip](https://github.com/15957871984/proof-of-done/releases/download/v1.0.0/qa.zip), inspect the files and extract the `qa/` folder into `$CODEX_HOME/skills/` (default `~/.codex/skills/`). If you already have a skill named `qa`, back it up outside the skills directory before replacing it. Restart Codex and type `$qa`. To uninstall, move that folder out of the skills directory and restart.

The installed skill contains only instructions, references, UI metadata and a license. It adds no runtime, API key or background service. Your agent supplies the tools and may spend additional time and tokens on tests and independent review.

## Three ways to use it

| Prompt | Scope |
| --- | --- |
| `$qa` | Revisit the last clear task. Completed work defaults to read-only. |
| `$qa Audit this report. Don't edit it.` | Recompute decisive figures, challenge assumptions and report gaps. |
| `$qa Fix the checkout bug and verify it.` | Reproduce, fix within scope, retest the trigger and check nearby flows. |

Try it on a chart export, a migration plan, a playable level or an analysis. The [domain guide](skills/qa/references/verification.md) gives concrete checks for each.

## What counts as done?

| Verdict | Evidence |
| --- | --- |
| **PASS** | Every applicable requirement has supporting evidence. |
| **FAIL** | At least one required condition is demonstrably broken. |
| **UNVERIFIED** | No confirmed violation, but a required check lacks evidence. |

The [29 checks](skills/qa/SKILL.md) include reserving unseen cases, comparing before and after, and checking the actual delivered version. When permitted and available, a [fresh reviewer](skills/qa/references/review.md) examines the candidate without seeing the first agent's verdict. Otherwise the agent reports the limitation and the substitute check.

These are instructions for an agent. Enforcement depends on the host, model and permissions. A passing verdict can still be wrong. For consequential decisions, inspect the evidence yourself.

## Help improve it

Bring a small case where a plausible answer fails a real requirement. Include the original prompt, synthetic input, expected observation, actual output and agent version. Keep private data and credentials out of issues. [Run the local checks](evals/README.md) before submitting a change.

Distributed under the [MIT License](LICENSE). Built in the [Agent Skills format](https://agentskills.io/specification).
