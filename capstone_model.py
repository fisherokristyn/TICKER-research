"""Apple valuation transmission into Meridian's Strategy B review."""
from math import isfinite

from apple_submission import WACC, project, value
from compliance import mandate_checks, verdict
from strategies import BASELINES

STRATEGY = "B · Cash + 60/40"
WEIGHTS = BASELINES[STRATEGY]
NAV = 100_000_000
REFERENCE_PRICE = 336.94
REFERENCE_DATE = "September 24, 2026, 2:06 p.m. EDT"
ILLUSTRATIVE_APPLE_IN_VT = 0.03
REVIEW_LOSS = 0.012


def committee_review(apple_value, apple_in_vt):
    """Pass company value into a static, Apple-only portfolio repricing."""
    rules = mandate_checks(WEIGHTS, NAV)
    result = {
        "mandate": verdict(rules),
        "rules": rules,
        "status": "UNVERIFIED",
        "action": "Defer the pilot. Resolve the scenario input. Allocate zero live dollars.",
        "impact": None,
    }
    if (apple_value is None or not isfinite(apple_value) or apple_value <= 0
            or apple_in_vt is None or not isfinite(apple_in_vt)
            or not 0 < apple_in_vt <= 1):
        return result
    # The archived quote sets the starting mark. Other holdings are unchanged by assumption.
    repricing = apple_value / REFERENCE_PRICE - 1
    impact = WEIGHTS[0] * apple_in_vt * repricing
    escalated = impact <= -REVIEW_LOSS
    return {
        **result,
        "status": "ESCALATE" if escalated else "PILOT REVIEW",
        "action": (
            "Defer the pilot for committee risk review. Allocate zero live dollars."
            if escalated else
            "Advance Strategy B to non-live pilot review only. Allocate zero live dollars."
        ),
        "impact": impact,
        "repricing": repricing,
        "apple_portfolio_weight": WEIGHTS[0] * apple_in_vt,
    }


def baseline():
    valuation = value(project())
    return valuation, committee_review(valuation["per_share"], ILLUSTRATIVE_APPLE_IN_VT)
