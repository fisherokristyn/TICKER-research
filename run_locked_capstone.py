"""Run the locked experiment after confirming the author's GitHub commit."""
import argparse
import json
import re
import subprocess

from apple_submission import WACC, project, value
from capstone_model import ILLUSTRATIVE_APPLE_IN_VT, committee_review

GITHUB = "https://github.com/fisherokristyn/TICKER-research.git"
PREDICTION = "docs/locked-prediction.md"
CHANGED_WACC = 0.11


def git(*args):
    return subprocess.check_output(["git", *args], text=True, stderr=subprocess.PIPE).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prediction_sha", help="Full GitHub commit SHA of your AI-off prediction")
    args = parser.parse_args()
    sha = args.prediction_sha
    if not re.fullmatch(r"[0-9a-fA-F]{40}", sha):
        parser.error("Provide the full 40-character GitHub prediction commit SHA.")
    try:
        git("fetch", GITHUB, "refs/heads/capstone")
        git("merge-base", "--is-ancestor", sha, "FETCH_HEAD")
        prediction = git("show", f"{sha}:{PREDICTION}")
        changed_files = git("diff-tree", "--no-commit-id", "--name-only", "-r", sha).splitlines()
    except subprocess.CalledProcessError:
        parser.error("Couldn't verify the prediction commit on the GitHub capstone branch.")
    if PREDICTION not in changed_files or not prediction:
        parser.error("The specified commit must contain the author's changed prediction file.")
    rows = project()
    print(f"Prediction: https://github.com/fisherokristyn/TICKER-research/commit/{sha}")
    for rate in (WACC, CHANGED_WACC):
        valuation = value(rows, wacc=rate)
        review = committee_review(valuation["per_share"], ILLUSTRATIVE_APPLE_IN_VT)
        print(json.dumps({"wacc": rate, "value_per_share": valuation["per_share"],
                          "portfolio_impact": review["impact"], "action": review["action"],
                          "status": review["status"], "mandate": review["mandate"]}))


if __name__ == "__main__":
    main()
