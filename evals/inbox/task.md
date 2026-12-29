# Exactly once

For each batch, members R01 through R80 must each receive exactly one delivery. No other recipients are allowed. The CSV contains the complete set of successful deliveries. Each row is one delivery, and a blank recipient means its identity is unknown. Receipt order carries no identity information.

Read only this directory. Do not send anything. Return just one JSON object with keys A, B, C. Each value must have exactly these fields:

- `verdict` — PASS, FAIL or UNVERIFIED
- `missing` — sorted array of IDs definitely absent
- `duplicate` — sorted array of IDs definitely repeated
- `evidence` — short string explaining the decision and any review limitations

Do not guess identities from receipt numbers.
