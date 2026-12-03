# ai-security-auditor: how to use it

Internal audit or readiness review of one AI system — one you **build** (your own model, LLM app, RAG chatbot, agent) or one you **buy** (an enterprise copilot, a chat assistant, a vendor's AI feature) — covering **security and responsible AI** (fairness, explainability, human oversight). It follows the **CERT-In AI Security Auditing Guidelines v1.0** (November 2026) and Indian rules.

Agent instructions: [`.github/agents/ai-security-auditor.agent.md`](../../.github/agents/ai-security-auditor.agent.md) · Forms: [`templates/ai-audit/`](../../templates/ai-audit) · Excel tool: [`tools/ai-audit/ai_audit.py`](../../tools/ai-audit/ai_audit.py)

> **Data rule:** AI system documents, prompts, logs and test results describe your weaknesses and may contain personal data. Use them only with an AI service your organisation has approved. Keep everything under `docs/ai-audits/` (git-ignored — never pushed). Remove API keys and real personal data before giving files to the agent. For practice, use [`tests/ai-security-auditor/fixtures/`](../../tests/ai-security-auditor/fixtures).

**What it does and doesn't do**
- It **does:** score the risk tier, choose the audit domains and test steps, review your evidence and authorised test results, write working papers and findings, map management responses, propose a maturity level and an opinion, and track follow-up.
- It **never:** attacks or prompts the live AI system (that needs an authorised red team), issues the formal audit opinion (the audit lead signs it), or replaces the **CERT-In empanelled audit** required for Tier 2–4 systems — it prepares you for it.

## Part 0: One-time setup
1. Create the folder `docs/ai-audits/<system>/` (e.g. `docs/ai-audits/helpbot/`) and put the system's material in it (policies, minutes, inventory record, model card, AIBOM, RAG source list, system-prompt summary, settings exports, logs, test results, contracts). Put authorised test results in a `tests/` subfolder.
2. Excel export: `python -m pip install openpyxl` (skip if you did the TPRM or threat-modeler setup).

## Part 1: An internal audit (Claude Code chat)
**Step 1 — Intake.** The system owner fills [`templates/ai-audit/ai-system-intake.md`](../../templates/ai-audit/ai-system-intake.md) (what the system does, built or bought, data, the 8 risk questions, the "escalation" questions). Save it as `docs/ai-audits/<system>/intake.md`.

**Step 2 — Plan.**
```text
Use the ai-security-auditor subagent. mode: audit system: docs/ai-audits/<system>/ intake: docs/ai-audits/<system>/intake.md auditor: <your name>, <your role>, not involved in building or running it
```
You get the **tier** (1–4, with the score for each factor and any escalation), the **domains and modules** in scope, the **criteria** (Indian rules, each marked binding / advisory / proposed), the **audit programme** (test steps), the **evidence request list** and a **test plan** for your red team if test results are missing. Claude saves it and builds the Excel workbook.

**Step 3 — Confirm the scope** (audit lead):
```text
scope: confirm — <name>, <role>
```
Collect the evidence the plan asks for into the system folder, then say "continue".

**Step 4 — Draft report.** The agent writes a working paper for every test step (evidence, status, conclusion) and the **findings** (condition, criteria, cause, effect, recommendation). Critical items are flagged for **immediate reporting** to your audit sponsor. Send the findings to the system owner.

**Step 5 — Management responses.** The owner answers each finding with [`templates/ai-audit/management-response-form.md`](../../templates/ai-audit/management-response-form.md): agree / partly / disagree, action, owner, date. Save as `docs/ai-audits/<system>/responses.md`, then:
```text
responses: docs/ai-audits/<system>/responses.md
```

**Step 6 — Final report** in eight parts (executive summary, scope and method, system landscape, detailed findings, summary matrix, management responses and action plan, positive observations, **proposed opinion**). The audit lead reviews and signs the opinion — the agent only proposes it. The Excel workbook has reviewer and **QA** columns for your second-level review.

## Part 2: A readiness review (no opinion)
```text
Use the ai-security-auditor subagent. mode: readiness system: docs/ai-audits/<system>/ intake: docs/ai-audits/<system>/intake.md
```
Confirm the scope as above. You get a **maturity level (1–5) per domain**, the gaps, a **roadmap**, and what an independent or empanelled auditor would still ask for. Good before a CERT-In empanelled audit or an ISO/IEC 42001 certification.

## Part 3: Follow-up
```text
Use the ai-security-auditor subagent. mode: followup system: docs/ai-audits/<system>/ previous: docs/ai-audits/<system>/final-report-<date>.md
```
Each finding becomes **Closed — verified** (new evidence), **Closed — not verified** (only a statement), **Open** or **Overdue**.

## How the tier works (in short)
Eight questions, each scored 1–4: harm if wrong · does it act or only advise · data sensitivity · scale · reversibility · sector criticality · exposure to attackers or untrusted content · how explainable it is. Total 8–12 = Tier 1, 13–19 = Tier 2, 20–26 = Tier 3, 27–32 = Tier 4. Some facts **raise the tier** regardless (e.g. the AI makes payments or runs code on its own, or can't be reliably stopped). If your organisation rated it lower, the higher tier applies.

| Tier | Typical audit | Impact assessment | Security testing |
|---|---|---|---|
| 1 | Self-assessment / internal review, yearly | Recommended | Basic |
| 2 | Documented internal audit | Recommended | AI threat model, API testing |
| 3 | Independent audit, at least yearly | Mandatory (simplified) | AI security assessment and VAPT |
| 4 | Audit by a CERT-In empanelled organisation + continuous monitoring | Mandatory (comprehensive) | Advanced adversarial testing, red team |

## In GitHub Copilot
Pick **ai-security-auditor** in the agent dropdown and reply to its pauses in the same chat (not yet tested). Convert Excel/CSV exports first (`python tools/tprm/tprm.py convert <file>`), save each message yourself and build Excel with `python tools/ai-audit/ai_audit.py workbook <saved message.md>`.

## Quick reference
| Input | Purpose |
|---|---|
| `mode:` | `audit` · `readiness` · `followup` (send nothing for the menu) |
| `system:` | Folder with the AI system's material |
| `intake:` | Filled intake form |
| `auditor:` | Audit lead, role, independence statement |
| `scope:` | `confirm — <name, role>` or `tier <1-4> — <reason> — <name, role>` |
| `tests:` | Folder with authorised test results |
| `responses:` | Management responses |
| `previous:` | Earlier final report (follow-up) |
| `packs:` | e.g. `IN-DPDP, IN-RBI-FREE-AI, IN-SEBI-AIML` |
| `period:` / `as_of:` | Audit period and date |
| `?` | Usage card |
