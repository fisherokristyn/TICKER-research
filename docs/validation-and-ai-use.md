# Validation and AI use

## Scope and provenance

- Corporate anchor: FY2025 Apple opening balances in the original Apple model. Archived comparison quote: $336.94 on September 24, 2026 at 2:06 p.m. EDT as recorded in Project 1. These are different dates. See the model's opening notes for the [Apple FY2025 filing](https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/aapl-20250927.htm) and original quote attribution.
- Portfolio inputs: Project 2's Strategy B static target and $100 million reserve. The 3% Apple share of VT and 1.20% portfolio loss threshold were introduced for this capstone as illustrative assumptions. Source coverage excludes live holdings, settlement, payouts, other instruments' repricing and reserve drift in the capstone snapshot.
- Multiply the VT target by the illustrative Apple weight inside VT and the percentage change from the archived quote to the modeled DCF value. Any computed loss at or above the proposed threshold escalates the pilot. The independent mandate result still requires verified portfolio-wide evidence.

## Locked Changed-Input Record

The author locked the [prediction on GitHub](https://github.com/fisherokristyn/TICKER-research/commit/ffb31d220665d31ae43ad1e7e6363f9e3bc82fb1) on December 9, 2026 at 11:03 p.m. EST. The author then reported a successful local run through `Run-Capstone.cmd`, which invoked `py run_locked_capstone.py ffb31d220665d31ae43ad1e7e6363f9e3bc82fb1` and verified the prediction commit. Results below use the precision the author reported.

Only Apple WACC changed, from 9.00% to 11.00%. Operating projections, terminal growth, quote, target weights, illustrative Apple exposure, threshold and mandate checks were held fixed.

| WACC | Apple DCF per share | Modeled portfolio impact | Pilot action | Mandate |
| --- | ---: | ---: | --- | --- |
| 9.00% | $124.61 | −1.10% | Advance Strategy B to non-live pilot review | UNVERIFIED |
| 11.00% | $95.15 | −1.25% | Defer the pilot for committee risk review | UNVERIFIED |

The locked prediction estimated about $96 per share, a loss of about 1.25% and a crossing of the 1.20% escalation threshold. The run produced $95.15, about a 23.6% fall from the baseline, and a 1.25% loss. The value decline and portfolio loss fell within the predicted ranges, and the pilot action changed as predicted. Both cases called for zero live dollars.

The forecast correctly expected the mandate verdict to stay unchanged, but named it “Do Not Initiate.” The app returned **UNVERIFIED** in both cases. “Do Not Initiate” describes an investment action. The mandate verdict reflects missing portfolio evidence on liquidity, issuer exposure and turnover. Changing WACC affects the scenario impact and pilot status while supplying none of that missing evidence. The original prediction remains intact.

## Generative AI

ChatGPT and Codex were used on December 9, 2026 to interpret assignment criteria, locate reusable components, draft the implementation, design tests and draft documentation. The model/version is not exposed in this chat. The capstone app's `capstone_ai.request_challenge()` passes the exact app evidence and prompt to the configured Purdue model. The model selects a case-specific tension and drafts an evidence request the committee can act on. Guarded output and human acceptance are required for a complete review packet. Suggestions have no authority over portfolio math, mandate outcomes or trade decisions.

The structural guard rejects unexpected keys, unknown topics, numerical text and malformed responses. A reviewer checks prose claims against the displayed evidence before accepting a request.

### Reviewed manual exchange

On December 10, 2026, the author reported using OpenAI Codex for the manual fallback. The specific model and version were not reported. The app displayed “The API response is unavailable. Use the manual prompt and record the API failure.” Purdue GenAI Studio also did not load in the browser. The [app export](reviewed-ai-challenge.txt) preserves the exact prompt and the JSON entered for the successful review.

The first paste was rejected with “Expected a JSON object.” Codex helped remove line breaks inside the quoted strings while preserving the response wording. The guard then accepted the JSON. The author's screenshot shows the verification checkbox selected, the committee-packet confirmation and the downloaded export.

Codex said the modeled loss being below the proposed threshold did not establish mandate compliance and asked for evidence about the threshold, settlement and payouts. The accompanying Codex-assisted review checked the request against the app. The baseline loss of 1.10% is below the proposed 1.20% pilot escalation threshold. That threshold is a capstone review rule. The mandate remains UNVERIFIED independently, and settlement and payout controls remain unresolved. The author accepted the evidence request in the app. The review qualifies it by asking the committee to confirm or revise the proposed threshold and separately obtain evidence on settlement, payouts and zero live allocation.

## Checks run on December 9, 2026

- Baseline reproduced the original Apple model's $124.61 per share. Strategy B's modeled portfolio impact was −1.1003%, with the action at PILOT REVIEW and mandate UNVERIFIED.
- Cross-component failure test kept the Apple value available and supplied a missing Apple-in-VT input to the portfolio review. The review withheld the portfolio impact, returned UNVERIFIED and deferred the pilot. The Streamlit failure path showed the defer action and no impact metric.
- Streamlit AppTest passed the baseline render, a missing-credential error, rejection of a fabricated numerical clearance claim, acceptance of a structurally valid evidence request and reset of acceptance when the response changed.
- The first Streamlit smoke check exceeded the default three-second test timeout on cold imports. The successful tests used a 45-second timeout. The legacy Project 2 UI test's app path was corrected to match the actual repository root.
- The changed-input runner's invalid-SHA path refused to run. During development, the 11% WACC scenario was reserved for the author's locked run.
- The Streamlit launch from the new Python 3.14 environment served the web page and health endpoint. All 15 tests passed after the legacy test path correction.
