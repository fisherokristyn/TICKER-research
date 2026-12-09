"""Purdue GenAI Studio integration and guard for committee challenges."""
import json
import os
from urllib.request import Request, urlopen

ENDPOINT = "https://genai.rcac.purdue.edu/api/chat/completions"
REVIEW_TOPICS = {"reference_date", "issuer_exposure", "portfolio_controls"}


def build_prompt(evidence):
    return (
        "You are the independent reviewer of a classroom investment committee case. "
        "Identify the most decision-critical tension between the Apple valuation scenario "
        "and the portfolio mandate or pilot proposal. Explain the tension and propose a "
        "specific evidence request capable of resolving it. Use only the supplied facts. "
        "Do not estimate numbers, invent sources, clear a mandate, or recommend a trade. "
        "Use no digits in your text. Return only a JSON object with exactly these keys: "
        "topic (reference_date, issuer_exposure, or portfolio_controls), challenge, evidence_request. "
        "Keep each of the last two fields between 20 and 500 characters.\n\n"
        + json.dumps(evidence, indent=2, sort_keys=True)
    )


def request_challenge(prompt):
    key = os.environ["GENAI_API_KEY"]
    model = os.environ["GENAI_MODEL"]
    payload = json.dumps({
        "model": model, "messages": [{"role": "user", "content": prompt}], "stream": False,
    }).encode("utf-8")
    request = Request(ENDPOINT, data=payload, headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json",
    })
    with urlopen(request, timeout=45) as response:
        reply = json.load(response)
    return reply["choices"][0]["message"]["content"]


def guard_challenge(raw):
    if not isinstance(raw, str) or len(raw) > 2500:
        raise ValueError("Expected a short JSON response.")
    try:
        answer = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError("Expected a JSON object.") from exc
    if not isinstance(answer, dict) or set(answer) != {"topic", "challenge", "evidence_request"}:
        raise ValueError("The response must contain exactly the three requested fields.")
    if not isinstance(answer["topic"], str) or answer["topic"] not in REVIEW_TOPICS:
        raise ValueError("The response used an unsupported evidence topic.")
    for field in ("challenge", "evidence_request"):
        body = answer[field]
        if (not isinstance(body, str) or not 20 <= len(body.strip()) <= 500
                or any(character.isnumeric() for character in body)):
            raise ValueError("The challenge and evidence request must be short and contain no numbers.")
    return answer
