# Release Invariant Evidence — market and system specification v2

## Ideal customer profile
EVM protocol CTO with impending release, audit firm with remediation backlog, wallet or custody engineering lead with explicit test scope. Do not pitch unscoped vulnerability scanning.

## Commercial offer and unit economics
Pre-audit invariant coverage and remediation verification; US$1,490 review / US$3,500 sprint price hypotheses. Quote by contract complexity and acceptance. Verify payer, budget, exact acceptance and cost before agreeing a contract. No assumed demand or collected revenue. Model contribution as collected service fee minus direct delivery, partner fees, compute and founder labor. Sell existing capability independently of productization.

## Benchmark and reuse matrix (2026-12-05)
- [OpenZeppelin](https://www.openzeppelin.com/faqs/securing-onchain-systems): Continuous security and pre-audit. Public documented reference, not measured parity.
- [Certora invariants](https://docs.certora.com/en/latest/docs/cvl/invariants.html): Formal rules and soundness limitations. Public documented reference, not measured parity.
- [Foundry](https://github.com/foundry-rs/foundry): Stateful testing. Public documented reference, not measured parity.
- [Echidna](https://github.com/crytic/echidna): Property fuzzing. Public documented reference, not measured parity.
- [Liquid Collective audits](https://liquidcollective.io/security-audits/): Observed independent audit procurement; historical not buyer lead. Public documented reference, not measured parity.

## System design
Authorized source revision → explicit invariant catalog → runner results and counterexamples → baseline/candidate regression → remediation evidence → independent acceptance.

## Acceptance metrics
Invariant coverage, failing cases reproduced, missing cases, regression count, scope and exact code revision; no guarantee of exploit absence.

## Current deliverable
Run `python workbench.py fixtures/workbench.json` and `python -m unittest discover -s tests -v`. The workbench accepts explicit evidence; synthetic tests do not establish upstream or production performance.

## Next production qualification
Run Foundry invariant tests on authorized, license-reviewed escrow and vesting corpus, retain minimized counterexamples and compare before/after remediation. Pin upstream revisions, verify licenses, run positive/negative tests, retain reproducible receipts. Use existing signal and execution infrastructure; no new paid service. Source-linked buyer response, accepted scope, actual delivery and cleared cash are distinct. Do not hold legitimate sales for benchmark completion.
