# Validation and AI use

## Scope and provenance

- Corporate anchor: FY2025 Apple opening balances in the original Apple model. Archived comparison quote: $336.94 on September 24, 2026 at 2:06 p.m. EDT as recorded in Project 1. These are different dates. See the model's opening notes for the [Apple FY2025 filing](https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/aapl-20250927.htm) and original quote attribution.
- Portfolio inputs: Project 2's Strategy B static target and $100 million reserve. The 3% Apple share of VT and 1.20% portfolio loss threshold were introduced for this capstone as illustrative assumptions. Source coverage excludes live holdings, settlement, payouts, other instruments' repricing and reserve drift in the capstone snapshot.
- Multiply the VT target by the illustrative Apple weight inside VT and the percentage change from the archived quote to the modeled DCF value. Any computed loss at or above the proposed threshold escalates the pilot. The independent mandate result still requires verified portfolio-wide evidence.

## Locked Changed-Input Record

Status: awaiting the student's AI-off prediction. The changed-input experiment has not been run.

Fixed experiment: change only Apple WACC, from 9.00% to 11.00%. Hold operating projections, terminal growth, quote, target weights, illustrative Apple weight, threshold and checks fixed. Compare Apple DCF value, portfolio impact, the pilot review status and mandate verdict. This is separate from the original Project 2 trading-cost experiment.

With AI off, make your own prediction for the direction of each output, any expected threshold crossing and decision effect, the reasoning, and what would surprise you. Write it in `docs/locked-prediction.md`, commit it to GitHub and retain the immutable commit URL before the changed run. Keep the prediction file intact. After it is visible on the GitHub capstone branch, keep AI closed and run `python run_locked_capstone.py FULL_PREDICTION_COMMIT_SHA` from the capstone checkout. The runner checks the commit against the GitHub branch before evaluating the changed WACC. After the run, append the exact command, run date, actual outputs, decision effect and any divergence diagnosis here.

## Generative AI

ChatGPT and Codex were used on December 9, 2026 to interpret assignment criteria, locate reusable components, draft the implementation, design tests and draft documentation. The model/version is not exposed in this chat. The capstone app's `capstone_ai.request_challenge()` passes the exact app evidence and prompt to the configured Purdue model. The model selects a case-specific tension and drafts an evidence request the committee can act on. Guarded output and human acceptance are required for a complete review packet. Suggestions have no authority over portfolio math, mandate outcomes or trade decisions.

The structural guard rejects unexpected keys, unknown topics, numerical text and malformed responses. It cannot verify prose claims, so a human compares each claim with the evidence and accepts or rejects the request. Record the model ID and date, exact prompt, raw response, challenged claim, evidence, and final disposition here. Pending a real model interaction. Test fixtures only exercise the guard and do not count as a live challenged-output case.


## Checks run on December 9, 2026

- Baseline reproduced the original Apple model's $124.61 per share. Strategy B's modeled portfolio impact was −1.1003%, with the action at PILOT REVIEW and mandate UNVERIFIED.
- Cross-component failure test kept the Apple value available and supplied a missing Apple-in-VT input to the portfolio review. The review withheld the portfolio impact, returned UNVERIFIED and deferred the pilot. The Streamlit failure path showed the defer action and no impact metric.
- Streamlit AppTest passed the baseline render, a missing-credential error, rejection of a fabricated numerical clearance claim, acceptance of a structurally valid evidence request and reset of acceptance when the response changed.
- The first Streamlit smoke check exceeded the default three-second test timeout on cold imports. The successful tests used a 45-second timeout. The legacy Project 2 UI test's app path was corrected to match the actual repository root.
- The changed-input runner's invalid-SHA path refused to run. The 11% WACC scenario was not evaluated.
- The Streamlit launch from the new Python 3.14 environment served the web page and health endpoint. All 15 tests passed after the legacy test path correction.
