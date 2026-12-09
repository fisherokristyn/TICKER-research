"""Meridian committee review with an Apple-specific scenario."""
from hashlib import sha256

import streamlit as st

from capstone_ai import build_prompt, guard_challenge, request_challenge
from capstone_model import (
    ILLUSTRATIVE_APPLE_IN_VT, NAV, REFERENCE_DATE, REFERENCE_PRICE, REVIEW_LOSS,
    STRATEGY, WACC, WEIGHTS, baseline,
)

st.set_page_config(page_title="Meridian Committee Review", layout="wide")
st.title("Meridian Committee Review")
st.caption("Strategy B · Apple valuation stress · Educational simulation")
try:
    valuation, review = baseline()
except (ArithmeticError, ValueError):
    st.error("Defer the pilot. Apple valuation could not be verified. Allocate zero live dollars.")
    st.stop()

if review["impact"] is None:
    st.error(review["action"])
    st.stop()

first, second, third = st.columns(3)
first.metric("Modeled Apple value per share", f"${valuation['per_share']:.2f}")
second.metric("Archived Apple reference quote", f"${REFERENCE_PRICE:.2f}")
third.metric("Modeled portfolio impact", f"{review['impact']:+.2%}")
st.caption(f"FY2025 opening balances · {WACC:.1%} WACC · Quote {REFERENCE_DATE}")
st.write(
    f"{STRATEGY} puts {WEIGHTS[0]:.1%} in VT. Illustrative Apple weight within VT is "
    f"{ILLUSTRATIVE_APPLE_IN_VT:.1%}, for {review['apple_portfolio_weight']:.3%} "
    f"of the portfolio. Apple repricing of {review['repricing']:+.2%} translates to "
    f"a ${abs(review['impact'] * NAV):,.0f} modeled loss on the reserve. "
    f"The proposed pilot review threshold is a {REVIEW_LOSS:.2%} portfolio loss."
)
st.subheader(f"Action · {review['status']}")
st.write(review["action"])
st.write(
    "**System recommendation · Revise.** Confirm dated holdings, funding and settlement "
    "controls, reserve maintenance and loss-policy interpretation before any decision-use approval."
)
st.table([{"Rule": rule.name, "Outcome": rule.status, "Evidence": rule.detail}
          for rule in review["rules"]])
st.caption(f"Combined mandate verdict: {review['mandate']}")

st.subheader("Independent AI challenge")
st.write(
    "The challenge proposes a specific evidence request for the committee. "
    "The review packet stays incomplete until a reviewer validates and accepts that request."
)
evidence = {
    "reference_date": (
        f"FY2025-anchored DCF value ${valuation['per_share']:.2f}; archived quote "
        f"${REFERENCE_PRICE:.2f} from {REFERENCE_DATE}; different valuation and quote dates."
    ),
    "issuer_exposure": (
        f"VT weight {WEIGHTS[0]:.1%}. Apple weight inside VT "
        f"{ILLUSTRATIVE_APPLE_IN_VT:.1%} is illustrative. Other exposures are held flat. "
        "Dated issuer holdings are missing."
    ),
    "portfolio_controls": (
        f"Modeled impact {review['impact']:+.2%}; proposed threshold {REVIEW_LOSS:.2%}; "
        f"mandate {review['mandate']}. Settlement and payout controls are unresolved. "
        + review["action"]
    ),
}
prompt = build_prompt(evidence)
with st.expander("Exact prompt for API or manual fallback"):
    st.code(prompt, language="text")
if st.button("Request Purdue GenAI Studio challenge"):
    st.session_state.pop("raw_challenge", None)
    try:
        with st.spinner("Requesting independent review"):
            st.session_state["raw_challenge"] = request_challenge(prompt)
    except (OSError, KeyError, ValueError, TypeError, IndexError):
        st.error("The API response is unavailable. Use the manual prompt and record the API failure.")
manual = st.text_area("Paste manual JSON response if the API failed")
raw_response = manual if manual.strip() else st.session_state.get("raw_challenge")
if raw_response is not None:
    with st.expander("Raw output for validation record"):
        st.text(raw_response)
    try:
        challenge = guard_challenge(raw_response)
    except ValueError as exc:
        st.error(str(exc))
    else:
        st.caption("Evidence to compare against the proposed challenge")
        st.text(evidence[challenge["topic"]])
        st.text(challenge["challenge"])
        st.text(challenge["evidence_request"])
        response_id = sha256(raw_response.encode("utf-8")).hexdigest()
        if st.checkbox("I verified the claims against the evidence and accept the evidence request",
                       key=response_id):
            st.success("Reviewed evidence request ready for the committee packet.")
            st.download_button("Save prompt and reviewed response",
                               f"{prompt}\n\nRaw response\n{raw_response}",
                               "reviewed-ai-challenge.txt")
