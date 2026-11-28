# BPO First-Job Pay & Rights Guide

A DS314 SDG 16 chatbot prototype for people applying to or starting their first BPO job in the Philippines. It explains selected pay and working-time concepts in beginner-friendly language, retrieves a small source-labeled knowledge base, offers an illustrative pay estimator, explains payslip terms, and finds official resources.

This is a class project, not legal advice, a DOLE service, or a payroll calculator. It does not decide whether an employer violated the law. See `PROJECT_PROPOSAL.md` for scope, architecture, tools, guardrails, and a demonstration plan.

## Setup (Windows PowerShell)

Use Python 3.11 or 3.12.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and set `GEMINI_API_KEY` to your own key. Do not commit `.env` or share the key. Then run:

```powershell
.\.venv\Scripts\python.exe main.py
```

Open <http://127.0.0.1:8000/>. On macOS or Linux, activate a Python 3.11/3.12 virtual environment and run `python -m pip install -r requirements.txt` followed by `python main.py`.

## Configuration

- `GEMINI_API_KEY`: required server-side Gemini API key.
- `GEMINI_MODEL`: optional model name; defaults to `gemini-3.1-flash-lite`.

## Project files

- `agent/prompt.py`: chatbot role, scope, tool guidance, and guardrails.
- `agent/controller.py`: Gemini model call and tool binding.
- `agent/workflow.py`: bounded LangGraph decide / execute loop.
- `agent/memory.py`: short-lived recent conversation history.
- `tools/registry.py`: validated Pydantic tool schemas.
- `tools/functions.py`: pay illustration, payslip explainer, and official-resource finder.
- `tools/retrieval.py` and `knowledge/`: lexical RAG implementation and source-labeled content.
- `web/`: interface.

## Sources and data limitations

The initial knowledge file is a short student-authored summary, not a complete legal corpus. It links to DOLE and NWPC pages. Wage rates and rules may change or depend on location, dates, coverage, and facts. Verify current information using the official links in the answer. No real worker records or personal payslips are included; any example values in a presentation should be fictional.

## Memory and privacy

The starter keeps up to ten recent messages per browser session in server memory. A new conversation clears it; it also expires after inactivity and resets when the server restarts. Do not enter personal identifiers, employer names, account numbers, passwords, or unredacted payroll details. This prototype has no database and is not hardened for public production use.

## Before submission

1. Review all knowledge-base claims and links with your instructor and check official pages for updates.
2. Run the demonstration scenarios in `PROJECT_PROPOSAL.md`; write down actual behavior and limitations.
3. Add screenshots and your actual test results to the report.
4. Add your own GitHub repository and Render URL after you create and deploy them.
5. Configure the API key as a Render environment variable. Never place it in GitHub.

## Deployment outline

At the repository root, use:

- Build command: `pip install -r requirements.txt`
- Start command: `python -m uvicorn main:app --host 0.0.0.0 --port $PORT`
- Environment variables: `GEMINI_API_KEY` and optionally `GEMINI_MODEL`

The repository and live Render URL are intentionally omitted until you create them under your own accounts.
