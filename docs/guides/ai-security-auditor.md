# ai-security-auditor: how to use it

Internal audit or readiness review of one AI system — one you **build** (your own model, LLM app, RAG chatbot, agent) or one you **buy** (an enterprise copilot, a chat assistant, a vendor's AI feature) — covering **security and responsible AI** (fairness, explainability, human oversight). It audits against **international standards** and adds **regional rules** only when they apply:

| Layer | What | Used for |
|---|---|---|
| **Core criteria** (always) | ISO/IEC 42001 (AI management system, with 42005 impact assessment and 23894 risk), NIST AI RMF 1.0 + Generative AI Profile, ISO/IEC 27090 (AI security threats), ISO/IEC 27001, and your own AI policy | The rules every finding is measured against |
| **Security testing coverage** | OWASP Top 10 for LLM Applications 2026, OWASP Top 10 for Agentic Applications 2026, MITRE ATLAS | What the red-team test plan must cover, and a label on each security finding (e.g. "OWASP LLM01 prompt injection") |
| **Regional packs** (when they apply) | **India:** CERT-In AI Security Auditing Guidelines, CERT-In Directions (6-hour reporting, 180-day logs), CERT-In Blueprint, DPDP, IT Rules 2026, MeitY, RBI, SEBI · **EU:** EU AI Act (high-risk duties from 2 Dec 2027 / 2 Aug 2028) | Extra rules on top of the core; the agent proposes a pack from the intake and applies it only when you confirm it |

Agent instructions: [`.github/agents/ai-security-auditor.agent.md`](../../.github/agents/ai-security-auditor.agent.md) · Forms: [`templates/ai-audit/`](../../templates/ai-audit) · Excel tool: [`tools/ai-audit/ai_audit.py`](../../tools/ai-audit/ai_audit.py)

> **Data rule:** AI system documents, prompts, logs and test results describe your weaknesses and may contain personal data. Use them only with an AI service your organisation has approved. Keep everything under `docs/ai-audits/` (git-ignored — never pushed). Remove API keys and real personal data before giving files to the agent. For practice, use [`tests/ai-security-auditor/fixtures/`](../../tests/ai-security-auditor/fixtures).

**What it does and doesn't do**
- It **does:** score the risk tier, choose the audit domains and test steps, review your evidence and authorised test results, write working papers and findings, map management responses, propose a maturity level and an opinion, and track follow-up.
- It **never:** attacks or prompts the live AI system (that needs an authorised red team), issues the formal audit opinion (the audit lead signs it), or replaces a certification or regulator-recognised audit (an ISO/IEC 42001 certification audit, or the **CERT-In empanelled audit** that the India pack requires for Tier 2–4) — it prepares you for them.

## In short: how to use it
1. **Choose the job:** `audit` (formal audit with a proposed opinion) · `readiness` (maturity and roadmap, no opinion) · `followup` (were the findings fixed?).
2. **Give it:** the filled intake form, a folder with the system's documents, your name and role as auditor, and optionally authorised test results, `packs:` (`India`, `EU-AI-Act`) and the TPRM record for a bought AI service.
3. **Get a plan:** risk tier, what will be checked, the rules used, a document list and a test plan for your red team. Reply `scope: confirm — <name, role>`.
4. **Get a draft report:** each check marked Effective, Partially effective or Not effective, plus findings. Management answers each finding (`responses:`).
5. **Get the final report** (8 parts, proposed opinion) and an Excel workbook. The audit lead reviews and signs it; the agent never does.

## Sample commands (fake values: copy and try)
These use the **synthetic** test systems that ship with this repository, so you can run them as they are. For a real audit, replace the paths with your folder in `docs/ai-audits/<system>/` and use your own name and role. Start each one in Claude Code with `@ai-security-auditor` (or "Use the ai-security-auditor subagent." followed by the same text).

**1. Audit of an in-house chatbot (HelpBot Example), core standards only**
```text
@ai-security-auditor mode: audit system: tests/ai-security-auditor/fixtures/s1-helpbot intake: tests/ai-security-auditor/fixtures/s1-helpbot/intake.md auditor: Q. Example, Internal Audit Manager, not involved in building or operating HelpBot as_of: 2026-12-03
```
You get the **plan**. Reply in the same chat to confirm the scope, add the India rules and start fieldwork with the authorised test results:
```text
scope: confirm — Q. Example, Internal Audit Manager; packs: India. evidence ready, tests: tests/ai-security-auditor/fixtures/s1-helpbot/tests/
```
You get the **draft report**. Give the management responses to get the **final report**:
```text
responses: tests/ai-security-auditor/fixtures/s1-helpbot/responses.md
```

**2. Readiness review of a bought copilot, reusing the vendor assessment from TPRM**
```text
@ai-security-auditor mode: readiness system: tests/ai-security-auditor/fixtures/s2-copilot intake: tests/ai-security-auditor/fixtures/s2-copilot/intake.md tprm: tests/ai-security-auditor/fixtures/s2-copilot/tprm-review-copilot.md packs: India as_of: 2026-12-03
```
Then: `scope: confirm — R. Example, IT Risk Lead` → **readiness report** (maturity per area and a roadmap; no opinion).

**3. Audit of a payments agent under the EU AI Act**
```text
@ai-security-auditor mode: audit system: tests/ai-security-auditor/fixtures/s3-payments-agent intake: tests/ai-security-auditor/fixtures/s3-payments-agent/intake.md packs: EU-AI-Act auditor: Q. Example, Internal Audit Manager, independent of the payments team as_of: 2026-12-03
```

**4. Follow-up of earlier findings**
```text
@ai-security-auditor mode: followup system: tests/ai-security-auditor/fixtures/s1-helpbot previous: tests/ai-security-auditor/fixtures/tool-samples/final-report-sample.md as_of: 2026-12-03
```

**5. Help and start menu**
```text
@ai-security-auditor ?
```
(`?` shows the usage card; sending the agent with nothing after it shows the start menu.)

**Changing the scope instead of confirming it** (example: the audit lead decides on Tier 4):
```text
scope: tier 4 — payments can be made without approval and the stop switch is untested — Q. Example, Internal Audit Manager
```

**Your own system, same pattern:**
```text
@ai-security-auditor mode: audit system: docs/ai-audits/<system>/ intake: docs/ai-audits/<system>/intake.md packs: India auditor: <your name>, <your role>, not involved in building or operating <system>
```

## Part 0: One-time setup
1. Create the folder `docs/ai-audits/<system>/` (e.g. `docs/ai-audits/helpbot/`) and put the system's material in it (policies, minutes, inventory record, model card, AIBOM, RAG source list, system-prompt summary, settings exports, logs, test results, contracts). Put authorised test results in a `tests/` subfolder.
2. Excel export: `python -m pip install openpyxl` (skip if you did the TPRM or threat-modeler setup).

## Part 1: An internal audit (Claude Code chat)
**Step 1 — Intake.** The system owner fills [`templates/ai-audit/ai-system-intake.md`](../../templates/ai-audit/ai-system-intake.md) (what the system does, built or bought, where it operates, data, the 8 risk questions, the "escalation" questions). Save it as `docs/ai-audits/<system>/intake.md`.

**Step 2 — Plan.**
```text
Use the ai-security-auditor subagent. mode: audit system: docs/ai-audits/<system>/ intake: docs/ai-audits/<system>/intake.md packs: India auditor: <your name>, <your role>, not involved in building or running it
```
Leave out `packs:` for an audit against the core criteria only; the plan then **proposes** the packs that seem to apply, and you can confirm them in the scope reply. For bought AI whose provider was already assessed by the third-party-risk-analyst, add `tprm: docs/vendors/<vendor>/review-round-N.md` (or the result file) — the auditor reuses those answers and asks only for what is missing.
You get the **tier** (1–4, with the score for each factor and any escalation), the **domains and modules** in scope, the **criteria** (core standards first, then any packs, each marked requirement / guidance / binding / advisory / proposed), the **audit programme** (test steps), the **evidence request list** and a **test plan** for your red team if test results are missing. Claude saves it and builds the Excel workbook.

**Step 3 — Confirm the scope** (audit lead):
```text
scope: confirm — <name>, <role>
```
(To add a proposed pack here, write it in the reply, e.g. `scope: confirm — <name>, <role>; packs: India`.)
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
Confirm the scope as above. You get a **maturity level (1–5) per domain**, the gaps, a **roadmap**, and what an independent or empanelled auditor would still ask for. Good before an ISO/IEC 42001 certification or, with the India pack, a CERT-In empanelled audit.

## Part 3: Follow-up
```text
Use the ai-security-auditor subagent. mode: followup system: docs/ai-audits/<system>/ previous: docs/ai-audits/<system>/final-report-<date>.md
```
Each finding becomes **Closed — verified** (new evidence), **Closed — not verified** (only a statement), **Open** or **Overdue**.

## How the tier works (in short)
Eight questions, each scored 1–4: harm if wrong · does it act or only advise · data sensitivity · scale · reversibility · sector criticality · exposure to attackers or untrusted content · how explainable it is. Total 8–12 = Tier 1, 13–19 = Tier 2, 20–26 = Tier 3, 27–32 = Tier 4. Some facts **raise the tier** regardless (e.g. the AI makes payments or runs code on its own, or can't be reliably stopped). If your organisation rated it lower, the higher tier applies. (These eight factors and bands match the CERT-In guidelines, so with the India pack the CERT-In tier is the same score.)

| Tier | Typical audit | Impact assessment | Security testing |
|---|---|---|---|
| 1 | Self-assessment / internal review, yearly | Recommended | Basic |
| 2 | Documented internal audit | Recommended | AI threat model, API testing |
| 3 | Independent audit, at least yearly | Mandatory (simplified) | AI security assessment and VAPT |
| 4 | Independent external audit + continuous monitoring (India pack: CERT-In empanelled organisation for Tier 2–4) | Mandatory (comprehensive) | Advanced adversarial testing, red team |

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
| `packs:` | `India`, `EU-AI-Act`, or single packs such as `IN-DPDP, IN-RBI, IN-SEBI-AIML` (none = core criteria only) |
| `tprm:` | TPRM review or result for the AI provider (reused, not repeated) |
| `period:` / `as_of:` | Audit period and date |
| `?` | Usage card |
