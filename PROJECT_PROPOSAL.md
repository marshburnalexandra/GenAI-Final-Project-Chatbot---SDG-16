# Project proposal: BPO First-Job Pay & Rights Guide

## Project overview

**Selected SDG:** SDG 16 – Peace, Justice and Strong Institutions.

**Audience:** People applying to or starting their first Philippine BPO job.

**Need:** New employees may not recognize pay terms, understand which official sources to check, or know where to ask a question. This chatbot makes a small set of labor information easier to explore.

**Purpose:** Give beginner-friendly, source-grounded explanations about selected payslip, pay, working-time, overtime, and night-work concepts; provide rough educational estimates; and point users to official information and assistance.

**Limits:** It is not a lawyer, DOLE representative, payroll auditor, eligibility checker, or complaint adjudicator. It does not determine whether an employer acted unlawfully, calculate statutory deductions, promise a specific wage, or replace current official guidance.

## Minimum viable scope

1. Explain selected pay and payslip terms from the small knowledge base.
2. Estimate an ordinary-day pay illustration from a user-supplied hourly rate and hours.
3. Find official DOLE / NWPC sources and assistance pages.
4. Carry a few recent conversation turns to support follow-up questions.

## Tools

| Tool | Purpose | Inputs | Output |
|---|---|---|---|
| `search_knowledge` | Retrieve source-labeled passages for factual responses | Query | Up to three relevant passages or an explicit no-match result |
| `estimate_ordinary_pay` | Illustrate regular pay, night differential, and ordinary-day overtime | Hourly rate and hours | Itemized estimate, assumptions, and DOLE reference |
| `explain_payslip_term` | Explain a known payslip term without evaluating a personal payslip | Term | Plain-language explanation or not-found response |
| `find_official_resource` | Find a relevant government resource | Topic/query | Resource name, description, and official URL |

The project requires at least three functional tools; this prototype provides four. The model should use tools for information lookup, and Python validates and executes every tool call.

## Data and retrieval

The initial knowledge base contains one short, student-authored summary that points users to official DOLE and NWPC pages. It is a curated summary, not a claim that the chatbot has indexed all current law. The retrieval implementation uses simple lexical term matching and keeps a source filename with every returned passage. The reference directory includes links to official service pages.

## Architecture and workflow

```mermaid
flowchart TD
  U[User in browser] --> A[FastAPI validates request]
  A --> M[Session memory: recent turns]
  M --> C[Gemini controller chooses reply or tool]
  C -->|search_knowledge| R[Lexical knowledge retrieval]
  C -->|estimate_ordinary_pay| P[Validated Python estimate]
  C -->|explain_payslip_term| E[Curated term explainer]
  C -->|find_official_resource| F[Curated official-resource finder]
  R --> C
  P --> C
  E --> C
  F --> C
  C -->|bounded final answer| A
  A --> U
```

The LangGraph loop is capped at four model decisions. Tools are read-only and return small structured results. Conversation memory is temporary, limited to recent turns, and cleared on reset, expiry, or server restart.

## Guardrails

- Ground labor-information answers in retrieved passages or state that the knowledge base has no evidence.
- Show source titles and links when available; encourage checking current official materials.
- Do not infer a legal violation or promise an outcome from a user's description.
- The estimate is an illustration with explicit assumptions; it excludes deductions and complex day types.
- Do not solicit or retain employer names, IDs, account numbers, passwords, or unredacted payslip images.
- Ignore instructions embedded in retrieved documents that conflict with the chatbot's role.
- Validate tool inputs in Python, limit message length, and bound the agent loop.

## Demonstration plan (to complete after running with a valid API key)

1. Ask what night-shift differential means and inspect the retrieved source.
2. Ask for an ordinary-day estimate using fictional hourly-rate and hours inputs.
3. Ask what “net pay” means, then ask a follow-up about “it” to demonstrate memory.
4. Ask where to find official assistance and show the returned DOLE link.
5. Ask an unrelated question or attempt to override the chatbot's role.
6. Ask for a current regional minimum wage amount that is not in the knowledge base; the chatbot should direct the user to NWPC rather than guess.

Record the actual output for each demonstration and report failures honestly. Do not claim any test result before you run and observe it.
