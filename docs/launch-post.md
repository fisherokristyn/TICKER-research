I used OpenAI ChatGPT and Codex to plan, build, test and document this project. I used Codex for the manual committee challenge after the Purdue GenAI Studio API failed and Claude for an independent comparison.

The analysis and decision are mine. This project is for education and is not investment advice.

# What happens when an Apple valuation reaches a portfolio committee

I built this capstone around a small decision for a fictional foundation. Would a severe Apple repricing change how its investment committee should handle a proposed portfolio pilot? The portfolio owns Apple indirectly through a global equity ETF. That connection let me reuse my corporate finance work on Apple and my investment management work on the Meridian Foundation Reserve in a single Streamlit app.

The committee has two decisions. It can decide what action to take on the portfolio and whether to trust this system for decision use. My proposed action is to advance Strategy B to review for a non-live pilot only, with zero dollars allocated live. I recommend revising the system before decision use. The pilot would give the committee a place to evaluate how payout timing, reserve monitoring and trade settlement would work together.

## From corporate value to portfolio impact

My Project 1 model projects cash flows from Apple's fiscal 2025 opening evidence and discounts them using a judgment-based cost of capital. At a nine percent weighted average cost of capital, it gives a value of about $124.61 per share. The app compares that with the $336.94 quote I archived in September 2026. Dates matter here. The model and the quote have different anchors, so I use the gap as an illustrative repricing shock. It cannot tell me that Apple will trade at the modeled price or when a repricing would happen.

To move from the company to the portfolio, I used the Strategy B target from Project 2. It holds 58.2% in VT, 38.8% in BND and three percent in cash. For the scenario I assumed that Apple makes up three percent of VT. That puts 1.746% of portfolio value into modeled Apple exposure. If the valuation gap were closed through a reduction in Apple's price and all other positions held their value, the reserve would lose about 1.10%, or $1.10 million on $100 million. This effect can be traced from the company valuation through the ETF weight to the portfolio result.

I introduced a proposed review threshold of 1.20% of portfolio value for this Apple-only shock. The baseline result stays below it. If a validated scenario reaches the threshold, the app recommends deferring the pilot for committee risk review. That threshold is a judgment for this exercise. The foundation's mandate checks run independently.

## What the committee still needs

At the target, Strategy B meets the three percent cash floor. In Project 2, its reserve share sometimes drifted below that floor after rebalancing. The capstone snapshot also lacks verified five-day liquidity and complete issuer-level evidence. ETF holdings need a documented availability date and consistent issuer mapping, including overlapping exposures. A committee preparing for a real decision would also need to confirm how much money can settle in time for payouts and how much turnover remediation would consume.

For the cross-component test, I removed the exposure estimate while keeping the corporate valuation available. The app withheld the portfolio result and deferred the pilot. That matters because even a successfully computed company value gives the committee no defensible loss estimate without a usable exposure input. The test also checked that the mandate stayed unverified and that the system continued to allocate zero live dollars.

## An independent challenge for the committee

Generative AI has a specific job in the workflow. It reviews the scenario and mandate evidence together, identifies a tension it considers material, and proposes an evidence request. It could, for example, focus on the mismatch between the dates used for valuation and the quote, or on the gap between the assumed Apple weight and the holdings required to assess concentration. A reviewer checks every claim against the evidence before an evidence request enters the committee packet. The app rejects responses with unexpected fields, unsupported topics or numerical text. The human review matters because prose can still assert facts the model was never given.

The changed-input test is designed to examine the link between the systems by changing the cost of capital while keeping the portfolio assumptions fixed. The prediction must be written with AI off and committed before the changed case runs. That preserves a record of what I expected and gives me a way to judge any departure from it. In the locked run, raising the cost of capital from nine to eleven percent brought the modeled value to $95.15 and the modeled portfolio loss to 1.25%. That crossed the threshold and deferred pilot review. The mandate stayed unverified in both cases.

The next committee decision depends on dated holdings, a workable reserve and payout process, and clarified loss and escalation rules. Resolving those questions could support pilot authorization and eventual reconsideration of the system. Until then, the committee can use the capstone to examine how an Apple scenario travels through the portfolio and what information would make that conclusion more reliable.
