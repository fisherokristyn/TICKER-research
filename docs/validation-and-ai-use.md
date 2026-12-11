# Validation and AI use

## Scope and provenance

- Corporate anchor: FY2025 Apple opening balances in the original Apple model. Archived comparison quote: $336.94 on September 24, 2026 at 2:06 p.m. EDT as recorded in Project 1. These are different dates. See the model's opening notes for the [Apple FY2025 filing](https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/aapl-20250927.htm) and original quote attribution.
- Portfolio inputs: Project 2's Strategy B static target and $100 million reserve. The 3% Apple share of VT and 1.20% portfolio loss threshold were introduced for this capstone as illustrative assumptions. Source coverage excludes live holdings, settlement, payouts, other instruments' repricing and reserve drift in the capstone snapshot.
- Multiply the VT target by the illustrative Apple weight inside VT and the percentage change from the archived quote to the modeled DCF value. Any computed loss at or above the proposed threshold escalates the pilot. The independent mandate result still requires verified portfolio-wide evidence.

### Material input lineage

| Input | Source and timing | Definition and treatment |
| --- | --- | --- |
| Apple financial base and shares | [Apple FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/aapl-20250927.htm), fiscal year ended September 27, 2025. [Project 1 model](../apple_submission.py) records the source locations and assumptions. | FY2025 opening values in USD millions and 14,773.260 million period-end shares. Projections cover FY2026–FY2030. Discount unlevered cash flows, add excess financial assets and subtract debt, then divide by shares. |
| Forecast and discount assumptions | [Project 1 model](../apple_submission.py), FY2025 valuation anchor | Tenor is five explicit years with year-end discounting and a terminal perpetuity. Baseline WACC of 9.00% and terminal growth of 2.50% are model assumptions. The locked change uses 11.00% WACC only. |
| Archived Apple quote | Recorded in [Project 1](../apple_submission.py) from Stock Analysis for September 24, 2026 at 2:06 p.m. EDT | $336.94 per share is a frozen comparison mark. No live feed or vendor refresh enters the run. The quote is later than the balance-sheet anchor, so the gap is used as a stress, with no probability or claim of same-date mispricing. |
| Portfolio size, allocation and restrictions | [Lab 13 case classification](../meridian-mandate-classification.md), [Project 2 weights](../strategies.py) and [mandate checks](../compliance.py) | $100 million modeled NAV. Strategy B sets aside 3% cash and assigns the other 97% in a 60/40 VT/BND split. The 60/40 split is a policy reference. The stress does not reproduce benchmark returns or a historical strategy ranking. |
| Apple exposure and escalation threshold | [Capstone assumptions](../capstone_model.py) | Illustrative 3.00% Apple weight within VT, or 1.746% of NAV, with other asset marks held flat. A proposed 1.20% loss of NAV escalates pilot review. Dated look-through holdings and independent mandate evidence are still required. |

The baseline uses committed constants and source citations. It does not bundle historical price or holdings feeds or rely on an omitted data file. Any later use of dated holdings must record the observation and publication dates, retain sources, and replace the illustrative exposure explicitly.

## Locked Changed-Input Record

I locked my [prediction on GitHub](https://github.com/fisherokristyn/TICKER-research/commit/ffb31d220665d31ae43ad1e7e6363f9e3bc82fb1) on December 9, 2026 at 11:03 p.m. EST. I then ran the experiment locally through `Run-Capstone.cmd`, which invoked `py run_locked_capstone.py ffb31d220665d31ae43ad1e7e6363f9e3bc82fb1` and verified the prediction commit. Results below are rounded to the displayed precision.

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

On December 10, 2026, I used OpenAI Codex for the manual fallback. The specific model and version were not reported. The app displayed “The API response is unavailable. Use the manual prompt and record the API failure.” Purdue GenAI Studio also did not load in the browser. The [app export](reviewed-ai-challenge.txt) preserves the exact prompt and the JSON entered for the successful review.

The first paste was rejected with “Expected a JSON object.” Codex helped remove line breaks inside the quoted strings while preserving the response wording. The guard then accepted the JSON. My screenshot shows the verification checkbox selected, the committee-packet confirmation and the downloaded export.

Codex said the modeled loss being below the proposed threshold did not establish mandate compliance and asked for evidence about the threshold, settlement and payouts. The accompanying Codex-assisted review checked the request against the app. The baseline loss of 1.10% is below the proposed 1.20% pilot escalation threshold. That threshold is a capstone review rule. The mandate remains UNVERIFIED independently, and settlement and payout controls remain unresolved. I accepted the evidence request in the app. The review qualifies it by asking the committee to confirm or revise the proposed threshold and separately obtain evidence on settlement, payouts and zero live allocation.

## Checks run on December 9, 2026

- Baseline reproduced the original Apple model's $124.61 per share. Strategy B's modeled portfolio impact was −1.1003%, with the action at PILOT REVIEW and mandate UNVERIFIED.
- Cross-component failure test kept the Apple value available and supplied a missing Apple-in-VT input to the portfolio review. The review withheld the portfolio impact, returned UNVERIFIED and deferred the pilot. The Streamlit failure path showed the defer action and no impact metric.
- Streamlit AppTest passed the baseline render, a missing-credential error, rejection of a fabricated numerical clearance claim, acceptance of a structurally valid evidence request and reset of acceptance when the response changed.
- The first Streamlit smoke check exceeded the default three-second test timeout on cold imports. The successful tests used a 45-second timeout. The legacy Project 2 UI test's app path was corrected to match the actual repository root.
- The changed-input runner's invalid-SHA path refused to run. During development, the 11% WACC scenario was reserved for my locked run.
- The Streamlit launch from the new Python 3.14 environment served the web page and health endpoint. All 15 tests passed after the legacy test path correction.

## Additional sensitivity and monitoring checks

I held the baseline Apple value and all Strategy B weights fixed and varied only illustrative Apple exposure within VT. This is a separate estimate sensitivity from the locked WACC run.

| Apple share of VT | Portfolio impact | Pilot status |
| --- | ---: | --- |
| 2.50% | −0.9169% | Pilot review |
| 3.00% | −1.1003% | Pilot review |
| 3.50% | −1.2836% | Escalate |

The crossing is about 3.272% within VT, calculated as the 1.20% loss threshold divided by the product of the 58.2% VT weight and the 63.02% Apple repricing magnitude. The additional exposure test uses the same `committee_review()` function as the dashboard.

To reproduce the exposure check from the capstone folder, run:

```powershell
py -c "from capstone_model import baseline, committee_review; v, _ = baseline(); print([(w, committee_review(v['per_share'], w)['impact']) for w in (0.025, 0.03, 0.035)])"
```


For the cash-buffer illustration, I subtracted a $750,000 payout from both starting cash and NAV on a $100 million reserve. Starting cash of 3%, 4% and 5% leaves 2.2670%, 3.2746% and 4.2821%, respectively, just after the payout. Market moves, trade costs and settlement delays could erode the cushion. The 4% and 5% cases are pilot test candidates. I would monitor the calendar-year loss rule weekly and check the rolling five-year CPI + 4 percentage point objective separately with matched data. This capstone does not reproduce the historical strategy ranking or claim that the return objective was met.

## AI output register

| Date | Tool | Contribution | Disposition and evidence |
| --- | --- | --- | --- |
| Dec. 9, 2026 | ChatGPT and Codex, model versions unavailable | Scope and implementation of the Apple-to-Meridian handoff | Used the Apple-specific forecast and Strategy B from the submitted source. The baseline, missing-input check and locked run exercised the handoff. |
| Dec. 10, 2026 | Codex, model version unreported | Proposed a committee evidence request about the mandate, pilot threshold, settlement and payouts | Accepted with a qualification. The baseline dashboard and source distinguish the proposed pilot escalation threshold from the mandate checks. The app first rejected the formatting. Fixing the JSON preserved the wording and allowed the review to proceed. |
| Dec. 10, 2026 | Anthropic Claude, model version unreported | Flagged sensitivity to the illustrative Apple weight and requested dated holdings | Qualified. The exposure sensitivity supports the pilot concern. The mandate check still requires portfolio-wide evidence. |
| Dec. 10, 2026 | Codex, model version unavailable | Reviewed both sets of prior grading feedback | Used the instructor's feedback to check the setup, documentation, decision triggers and privacy. Kept the locked prediction and reported outputs intact. |

The manual challenge helped identify an operational issue the valuation alone could not resolve. Its request needed a clearer distinction between a proposed pilot gate and mandate requirements. The failed paste also showed why format checks and human evidence review are both necessary. Both outputs were generated from the same prompt. I saved the [Codex export](reviewed-ai-challenge.txt) and [Claude export](reviewed-ai-challenge-claude.txt). The prompt text matches and both saved responses pass the structural guard.

### Independent comparison

| Tool | What it prioritized | What the evidence supports |
| --- | --- | --- |
| OpenAI Codex | Settlement, payouts, and the distinction between the pilot threshold and mandate compliance | The dashboard reports a baseline loss below the proposed threshold while the mandate is UNVERIFIED. Keep the request for documented payout and settlement controls. |
| Anthropic Claude | Dated fund holdings to replace the assumed Apple weight | The exposure test moves from a 1.1003% loss at a 3.00% Apple weight inside VT to a 1.2836% loss at 3.50%, crossing the 1.20% pilot trigger. Keep the request for official holdings and their publication dates. |

Claude overstates the case by saying the loss is below the threshold “only because” the Apple weight is illustrative. The outcome depends on both the weight and the size of the modeled repricing. Its suggestion that the mandate verdict hinges on this input also needs qualification. A verified Apple weight improves the stress estimate. It does not verify aggregate issuer exposure, five-day liquidity or annual turnover. The committee should seek official look-through holdings aligned to the decision date and retain Codex’s separate requests for settlement and payout evidence.

## Fresh GitHub checkout on December 10, 2026

- Cloned the published capstone branch at `f7bf029` into a separate directory and created a new Windows Python 3.14.7 virtual environment. Installed the tracked `requirements.txt`. The resolved environment included Streamlit 1.68.0, pandas 3.1.2, NumPy 2.5.5, pandas-market-calendars 5.7.1 and yfinance 1.8.0.
- The first launch attempt started before installation finished and returned “No module named streamlit.” After installation finished, Streamlit served the app with HTTP 200 and reported a healthy server. The app rendered $124.61 per share, the $336.94 archived quote, and −1.10% portfolio impact with no market-data file or API key required.
- The fresh environment passed all 15 tests with `python -m unittest discover -v`. The locked WACC experiment was not rerun for this check. Subsequent edits addressed documentation and legacy contact information while the runnable source and dependencies stayed at the tested revision.

## Submission audit and additional known-answer checks

On December 10, 2026, I used Codex to audit the Brightspace rubric and checklist against the capstone and prior grading feedback. I verified the existing cold-run evidence and cross-checked the pilot trigger with independently recomputed arithmetic. The exact baseline handoff was `0.582 × 0.03 × (124.6141401801889 / 336.94 − 1) = −0.0110025806151063`, or a 1.1003% NAV loss. It agrees with the app.

| Input check | Observed behavior |
| --- | --- |
| Apple scenario value equals the $336.94 reference price | Zero portfolio impact. Pilot review remains open. |
| Synthetic Apple values of $105.40 and $105.30, at the same 3% exposure within VT | Unrounded losses of 1.199824% and 1.200343% respectively. The first remains in pilot review and the second escalates. The mandate remains UNVERIFIED in both. |
| Non-finite Apple exposure | Withheld the impact and deferred the pilot. The mandate remains UNVERIFIED. |

The synthetic values probe the action boundary. They are separate from the locked WACC run. The trigger uses unrounded impact. Figures that round to the same displayed percentage can therefore lead to different actions on opposite sides of the threshold.
