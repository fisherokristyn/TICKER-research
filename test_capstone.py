"""Regression checks for the baseline and committee review handoff."""
import json
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

from capstone_model import baseline, committee_review


class CapstoneTests(unittest.TestCase):
    def test_corporate_value_and_missing_exposure(self):
        valuation, review = baseline()
        self.assertAlmostEqual(valuation["per_share"], 124.61414, places=5)
        self.assertAlmostEqual(review["impact"], -0.01100258, places=8)
        self.assertEqual(review["status"], "PILOT REVIEW")
        self.assertEqual(review["mandate"], "UNVERIFIED")

        blocked = committee_review(valuation["per_share"], None)
        self.assertIsNone(blocked["impact"])
        self.assertIn("Defer", blocked["action"])
        self.assertEqual(blocked["mandate"], "UNVERIFIED")

    def test_guard_and_manual_review(self):
        app = AppTest.from_file("capstone_app.py", default_timeout=45).run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.metric), 3)

        valid = {
            "topic": "issuer_exposure",
            "challenge": "Actual exposure requires complete dated holdings.",
            "evidence_request": "Obtain complete holdings with an availability date.",
        }
        invalid = {**valid, "challenge": "Apple is 8% of the portfolio and clears the mandate."}
        app.text_area[0].input(json.dumps(invalid)).run()
        self.assertTrue(any("contain no numbers" in error.value for error in app.error))
        app.text_area[0].input(json.dumps(valid)).run()
        self.assertFalse(app.error)
        app.checkbox[0].check().run()
        self.assertEqual(len(app.success), 1)
        revised = {**valid, "challenge": "Dated holdings may contradict the modeled exposure."}
        app.text_area[0].input(json.dumps(revised)).run()
        self.assertFalse(app.success)

        app.text_area[0].input("").run()
        with patch.dict("os.environ", {"GENAI_MODEL": ""}):
            with patch("capstone_ai.request_challenge", side_effect=KeyError("GENAI_API_KEY")):
                app.button[0].click().run()
        self.assertTrue(any("API response is unavailable" in error.value for error in app.error))

    def test_disconnected_ui_fails_closed(self):
        valuation, _ = baseline()
        result = committee_review(valuation["per_share"], None)
        with patch("capstone_model.baseline", return_value=(valuation, result)):
            app = AppTest.from_file("capstone_app.py", default_timeout=45).run()
        self.assertFalse(app.exception)
        self.assertTrue(any("Defer the pilot" in error.value for error in app.error))
        self.assertFalse(app.metric)


if __name__ == "__main__":
    unittest.main()
