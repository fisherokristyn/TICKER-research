I used OpenAI ChatGPT and Codex for planning, coding, testing and drafting documentation. I used Codex for the manual committee challenge after the Purdue GenAI Studio API failed and Claude for an independent comparison.

The analysis and decision are mine. This project is for education and is not investment advice.

# Meridian Committee Review

This FIN 43900 capstone combines Apple's FY2025-based corporate valuation with the Meridian Foundation's Strategy B portfolio. It evaluates a non-live pilot and the readiness of the system for decision use.

## Start the app

Use Python 3.14. From the repository root on Windows:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run capstone_app.py
```

On macOS or Linux, use `python3.14` to create the virtual environment and `.venv/bin/python` for the last two commands. Open the local URL shown in the terminal. The baseline needs no credentials or data downloads after installing dependencies. All baseline inputs are committed in the Apple model and Strategy B modules. The capstone does not claim to reproduce Project 2’s historical replay.

PowerShell users can set their Purdue key and available model in their local environment as `GENAI_API_KEY` and `GENAI_MODEL` before starting Streamlit. See the [Purdue API guide](https://docs.rcac.purdue.edu/services/genai/api/) for access and model IDs. Select **Request Purdue GenAI Studio challenge**. If the call fails, record the failure, copy the exact app prompt into a generative AI tool, paste the unedited response into the app and record how you validated or corrected it. Accept the evidence request only after checking the claims. The app offers a download of the exact prompt and raw response after acceptance.

Run the tests from the repository root with `.\.venv\Scripts\python.exe -m unittest discover -v` on Windows or `.venv/bin/python -m unittest discover -v` on macOS or Linux.

## Source and evidence

- Project 1 supplies `apple_submission.project()` and `apple_submission.value()`. The separate `dcf.py` uses training inputs, so the capstone uses the Apple-specific model.
- Project 2 supplies Strategy B from `strategies.BASELINES` and the checks in `compliance.mandate_checks()` and `compliance.verdict()`. The original Project 2 replay remains in `app.py`.
- The new transmission and decision are in `capstone_model.committee_review()`. Each percentage uses a decimal internally. The scenario holds every other position flat and keeps mandate evidence independent of assumed Apple exposure.
- [Decision memo](docs/decision-memo.md), [validation and AI use](docs/validation-and-ai-use.md), [visible output](docs/visible-output.md), [launch post](docs/launch-post.md) and [submission manifest](docs/manifest.md).

The capstone branch preserves the original main branch. The validation record links the locked GitHub prediction and reports the subsequent changed-input results.
