# third-party-risk-analyst: how to use it

From "the business wants a new vendor" to a decision pack your approver can sign — and afterwards, reviews of existing vendors, a priority list for your whole vendor list, and exit checks.

Agent instructions: [`.github/agents/third-party-risk-analyst.agent.md`](../../.github/agents/third-party-risk-analyst.agent.md) · Forms: [`templates/tprm/`](../../templates/tprm) · Excel tool: [`tools/tprm/tprm.py`](../../tools/tprm/tprm.py)

> **Data rule:** vendor contracts, SOC reports and questionnaires are confidential (often under an NDA), and screening results contain personal data. Use them only with an AI service your organisation has approved. Keep everything under `docs/vendors/` — that folder is git-ignored, so nothing is pushed to GitHub. For practice, use the synthetic vendors in [`tests/third-party-risk-analyst/fixtures/`](../../tests/third-party-risk-analyst/fixtures).

**What the agent does and doesn't do**
- It **does:** rate the vendor, choose what to ask for, check every answer against evidence, list the gaps, draft follow-up questions, prepare the decision pack and keep track of dates.
- It **never:** approves or rejects a vendor, accepts a risk, decides whether a sanctions hit is real, contacts the vendor, or signs off QA. People do that; the agent records it.

## Part 0: One-time setup (about 10 minutes)

1. **Folders.** In the VS Code file explorer create:
   ```text
   docs/vendors/_policy/            ← your company policy file goes here
   docs/vendors/_policy/original/   ← (optional) your full policy PDF / Word file
   ```
2. **Policy file.** Copy [`templates/tprm/policy-template.md`](../../templates/tprm/policy-template.md) to `docs/vendors/_policy/policy.md` and fill it in from your company's TPRM policy (tiers, thresholds, review frequency, evidence per tier, approvers, mandatory contract clauses). Empty rows use the agent's defaults. Tip: you can put your policy PDF in `original/` and ask Claude, in a normal chat (not the agent), *"Draft docs/vendors/_policy/policy.md from the policy in docs/vendors/_policy/original/ using the template"* — then **check and approve the draft yourself**; it becomes the rulebook. You only do this once; the agent reads it automatically on every run.
3. **Excel support** (for the vendor questionnaire and the assessment workbook). You need Python with `openpyxl`. If you already ran the threat-modeler setup, you have it. Otherwise, in VS Code open **Terminal → New Terminal** and run:
   ```powershell
   python -m pip install openpyxl
   ```
   No Python? Run the threat-modeler setup script once: `powershell -ExecutionPolicy Bypass -File tools\threat-modeler-export\setup.ps1`, then close and reopen VS Code.

## Part 1: A new vendor (Claude Code chat)

Replace `<vendor>` with a short folder name, e.g. `payflow`.

### Step 1: The business owner fills the intake form
Start the agent without a form:
```text
Use the third-party-risk-analyst subagent. type: new vendor: <vendor>
```
It shows the intake questions (about 45 short questions: data, access, business impact, regulation, technology), and Claude saves them as an **Excel file** `docs/vendors/<vendor>/intake-form-<vendor>-<date>.xlsx`. Send that file to the business owner. (Without Claude Code: `python tools/tprm/tprm.py intake --vendor "<vendor>"`, or send the Markdown form [`templates/tprm/intake-form.md`](../../templates/tprm/intake-form.md).)

`Don't know` is allowed — the agent treats it as **High** until someone confirms. Save the returned file in `docs/vendors/<vendor>/` and say `continue`; Claude converts it and runs the plan.

### Step 2: Get the plan
```text
Use the third-party-risk-analyst subagent. type: new vendor: <vendor> intake: docs/vendors/<vendor>/intake-<engagement>.md
```
Add `regimes: EU-DORA, IN-RBI, IN-DPDP` if your policy file doesn't list them. The agent returns a **plan**: the tier and why, the two ratings (inherent risk and criticality), any regulatory flags, which questionnaire areas apply, and in **section 6** two to-do lists — the **documents to request from the vendor** (each with the questions it answers) and the **website tests to run**. Claude saves it as `docs/vendors/<vendor>/plan.md`.

### Step 3: Confirm the tier (you)
Read the tier and the reasons. If you agree:
```text
tier: confirm — <your name>, <your role>
```
If not: `tier: 2 — <reason> — <your name, role>` (a lower tier than proposed needs the TPRM lead).

### Step 4: Run the website tests (you — required)
These free public sites show what anyone on the internet can see about the vendor's **email security** (SPF, DKIM, DMARC, encrypted mail) and **website security** (HTTPS, certificate, security headers). You run them by hand in your browser — the agent never tests the vendor.

**Required** for every vendor domain used for the service or for email with you (your policy can make them optional for Tier 4). If the vendor has no such domain (e.g. on-site staff only), the plan says `Website tests: N/A` and you skip this step.

| Site | What it checks | Required? |
|---|---|---|
| **Internet.nl** — *Test your email* | SPF, DKIM, DMARC, STARTTLS, DANE, DNSSEC | Yes |
| **Internet.nl** — *Test your website* | HTTPS and redirect, HSTS, TLS, certificate, security headers, `security.txt`, DNSSEC | Yes |
| **MECSA** (European Commission) | Email: STARTTLS, certificates, SPF, DKIM, DMARC, DANE, DNSSEC | Yes |
| **SSL Labs** — *SSL Server Test* (leave "Do not show the results on the boards" ticked) | TLS versions and grade, certificate details (who it was issued to), server version | Yes |
| Mozilla HTTP Observatory (its scan history is public) | Web security headers with a grade | Optional |
| A blacklist checker (e.g. MXToolbox, MultiRBL) | Whether the vendor's mail servers are on spam lists | Optional |

**How to save each result** — any of these works:
1. **Print → Save as PDF** (Ctrl+P, destination "Save as PDF"). Works on most sites.
2. **Copy and paste the text** — best when a site has no download button: copy [`templates/tprm/website-report-template.md`](../../templates/tprm/website-report-template.md), fill in the four header lines (site, domain, date, your name), then on the results page press **Ctrl+A**, **Ctrl+C** and paste below the line. Expand collapsed sections first.
3. **Full-page screenshot** — Edge: Ctrl+Shift+S → *Capture full page*; Chrome: F12 → Ctrl+Shift+P → *Capture full size screenshot*. (Copilot may not read images; prefer 1 or 2 there.)

Save them in `docs/vendors/<vendor>/evidence/external/` as `<site>-<domain>-<YYYY-MM-DD>.<pdf|png|md>`, e.g. `internetnl-email-payflow.example.com-2026-12-03.md`. The **domain and date must be visible** — on the page, or in the template header (then recorded as "as stated by" you). If the pasted text shows a different domain than your header, the agent won't use it. Use the sites normally, one domain at a time; no scripts or bulk tools.

Optional extras for the same folder: a security-ratings export (BitSight, SecurityScorecard, UpGuard…) and a saved copy of the vendor's trust-centre page.

How the agent treats these results:
- They count as evidence **only for the email and website questions**, are **point-in-time** (older than 90 days = out of date) and say nothing about internal controls.
- Grades and scores (e.g. "A", "71%") are recorded but **never change the tier**.
- If two sites disagree, it lists both and asks you or the vendor to resolve it.
- If the certificate or a ratings export names another company, it flags it (`AT-#`) so you can confirm the site really belongs to the vendor.
- Trust-centre badges stay the vendor's **claims** — the real reports go on the document request. Confirm ISO certificates yourself in the certification body's public register.

### Step 5: Send the document request and run screening (you)
- Email the vendor the **document request from plan section 6** (SOC 2 Type II report + bridge letter, ISO/IEC 27001:2022 certificate with Statement of Applicability, pen-test summary, key policies, subcontractor list, BC/DR test, financials, insurance… — the list depends on the tier). Put what arrives in `docs/vendors/<vendor>/evidence/`.
- Don't ask the vendor for contract clauses (take them from your contract draft), screening results (your own tools) or website results (Step 4). For sensitive items (risk registers, detailed diagrams, full pen-test reports) ask for summaries, or view them on a screen-share and save your notes as `viewed by <name>, <date> — not received`.
- Run screening (company registry, owners, sanctions, adverse media, financials) in your company's tools and save the results in the evidence folder.

### Step 6: Pre-fill the questionnaire
When the documents and test results are saved:
```text
prefill — domains: payflow.example.com
```
Claude runs the agent and builds `questionnaire-<vendor>-<date>-prefilled.xlsx`. How the agent pre-fills:
- every pre-filled answer shows its **source** (e.g. "SOC 2 report, CC6.1" or "Internet.nl email test, 2026-12-03") and, in the agent's message, its **strength** (independent report = Verified; vendor policy = Documented; website test = Observed externally);
- a policy pre-fills what the policy *requires*, never that it is done; a failed test is pre-filled as what was seen (e.g. "DMARC p=none observed"), never "Yes";
- anything the documents don't clearly answer is **left blank for the vendor**; it never pre-fills "No" or "N/A" to skip an area;
- early problems are listed (e.g. a subcontractor on the vendor's list that the SOC report doesn't mention);
- the Evidence tab shows which documents arrived and which are still needed.

(No documents yet? It pre-fills from the website tests only and says so.)

### Step 7: Send the questionnaire (you)
Send the pre-filled Excel and the list of documents still missing. The vendor picks **Confirm** or **Correct** for each pre-filled answer, answers the blank questions, and an officer signs the **Declaration** tab (also available as [`templates/tprm/vendor-declaration.md`](../../templates/tprm/vendor-declaration.md)). Every question shows **Evidence to provide (if Yes or Partly)** — the documents that back the answer — so the vendor knows what to attach; for a No or N/A the vendor explains instead (and gives a plan and date for a control it doesn't have). If the vendor uses AI, the *Artificial intelligence* tab has 3 to 25 questions depending on the **AI level** in the plan (AI-1 light, AI-2 standard, AI-3 deep: customer-facing, sensitive data, agents or decisions about people); questions that don't apply are left out. Some answers are **AI red flags** (for example training on your data without a contractual opt-out, or no notice before a model change) and become a High finding. Usually 2–6 weeks. Put the returned file and any new documents in `docs/vendors/<vendor>/evidence/` and say `continue`.

### Step 8: Review (Claude Code chat — new chat is fine)
```text
Continue the third-party-risk-analyst assessment for <vendor>.
```
Claude converts the returned Excel to text (macros are never run) and runs the agent with the plan, the tier, the pre-fill and the evidence. You get **review round 1**:
- the vendor's corrections, contradictions and unconfirmed answers first — a vendor "Confirm" never makes evidence stronger, and a correction that conflicts with a document or test is **Contradicted** until explained;
- every document checked (in date? right edition? covers the service?), SOC 2 exceptions and the controls you must run yourself;
- every answer marked **Verified · Verified with exception · Observed externally · Documented · Claimed · Contradicted · Expired · Missing · N/A**;
- findings so far, **follow-up questions for the vendor** (including an unsigned declaration), and **questions for your teams** (Privacy, Legal, Compliance, Resilience, screening).

Send the follow-up questions; when the answers come back, put them in the evidence folder and say:
```text
next: continue
```
(or `next: finalise — <reason>` to stop asking). There are at most 3 rounds.

### Step 9: The decision pack
After `finalise` (or round 3), Claude saves `result-<date>.md` and builds the **assessment workbook** `assessment-<vendor>-<date>.xlsx`: summary, tier, scoping, evidence, one tab per area with assessor and **QA** columns, findings, actions, conditions, specialist inputs, contract check, fourth parties and decision log. A **second reviewer** checks it (QA) — the agent never does.

The report lists the decision options **without recommending one**.

### Step 10: Record the decision
The named approver decides (your policy says who). Then:
```text
decision: approve with conditions — <name>, <role>, <YYYY-MM-DD>, CON-1, CON-2
```
Other options: `approve`, `reject`, `accept risk F-3 — <name, role>, <date>, expiry <date>`, `exception F-5 — …`. The agent flags anything incomplete (no conditions, no expiry, approver below the policy level). Claude saves `decision-<date>.md` — the record you use next time.

## Part 2: An existing vendor

### Scheduled review
The business owner fills the **change form** ([`templates/tprm/change-form.md`](../../templates/tprm/change-form.md)): what changed since last time. Then:
```text
Use the third-party-risk-analyst subagent. type: review vendor: <vendor> previous: docs/vendors/<vendor>/decision-<date>.md change: docs/vendors/<vendor>/change-<date>.md evidence: docs/vendors/<vendor>/evidence/
```
The agent reads the **last tier from the saved record** (not from memory), recalculates it, and shows `Previous: Tier 3 → Proposed: Tier 2 — because …`. Higher tiers apply at once; lower tiers need the TPRM lead. It refreshes only expired or affected evidence and shows old findings as **Fixed · Still open · Overdue**. Then Steps 3–10 as above (only for the areas that changed).

**Quarterly checks (Tier 1):** run the same test sites again, save the new PDFs next to the old ones, and include the folder as `external:` in the review — the agent lists what **got worse** (e.g. DMARC weakened, certificate expiring within 30 days, a mail server newly blacklisted).

### Something happened (trigger)
```text
type: trigger vendor: <vendor> previous: <latest record> change: <what happened, e.g. "vendor reported a data breach on 2026-12-01">
```

### Vendor leaving (exit)
```text
type: exit vendor: <vendor> previous: <latest record> evidence: docs/vendors/<vendor>/exit/
```
Checks data return, certified deletion, access removal, open findings and regulatory register updates.

## Part 3: Your whole vendor list (portfolio)
Export your vendor list (Excel or CSV) to `docs/vendors/_register/vendors.csv` (columns such as vendor, tier, last review, services, data, owner). If it's Excel, Claude converts it first. Then:
```text
Use the third-party-risk-analyst subagent. type: portfolio register: docs/vendors/_register/vendors.csv
```
You get a **priority list** (never-assessed critical vendors first, then overdue reviews and expiring evidence), concentration and gaps in your register. Suggested tiers from a list are always marked *unverified* — assess them properly with `type: new` or `type: review`.

For an Excel register of everything you've already assessed: `python tools/tprm/tprm.py register docs/vendors`.

## How the tier is decided (in short)
| Rating | Comes from | Examples |
|---|---|---|
| **Inherent risk** | What the vendor can see or touch | Customer personal data and volume, card data, access to critical systems, privileged access, regulated activity, cloud, AI on your data |
| **Criticality** | What happens to you if the vendor stops | Critical business service, time to harm, customers affected, how long to replace, concentration |
| **Tier** | Both, plus "automatic Tier 1" rules | e.g. critical service with harm within 4 hours → Tier 1 |
| **Residual risk** | After the evidence review | Open findings, missing independent assurance |

Unknown answers count as **High**. Spend never sets the tier. Your policy file can change the thresholds.

## In GitHub Copilot
Pick **third-party-risk-analyst** in the Copilot Chat agent dropdown and reply to its pauses in the same chat (not yet tested). Copilot does not save files or run tools for you, so:
- convert Excel questionnaires first: `python tools/tprm/tprm.py convert docs/vendors/<vendor>/evidence/<file>.xlsx`;
- save each message yourself (plan, prefill, result) and build Excel files with `python tools/tprm/tprm.py questionnaire <saved plan.md> --prefill <saved prefill.md>` or `workbook <saved result.md>`.

## Quick reference
| Input | Purpose |
|---|---|
| `type:` | `new` · `review` · `trigger` · `portfolio` · `exit` (send nothing to get the menu) |
| `vendor:` | Vendor folder name under `docs/vendors/` |
| `intake:` / `change:` | Business-owner forms |
| `evidence:` | Folder with the vendor's documents, the returned questionnaire (converted), screening results, contract draft |
| `tier:` | `confirm — <name, role>` or `<1-4> — <reason> — <name, role>` |
| `next:` | `continue` or `finalise — <reason>` after a review round |
| `decision:` | The approver's decision, recorded exactly |
| `previous:` | The latest saved record (`decision-<date>.md`) |
| `regimes:` / `sector:` | e.g. `EU-DORA, UK-PRA, US-Interagency, IN-RBI, IN-DPDP`; `sector: general` for non-financial companies |
| `policy:` | Only to use a different policy file |
| `as_of:` | Date for expiry and overdue checks |
| `public_lookups: on` | Allow a public company-registry lookup of the legal entity |
| `domains:` | Vendor domains you confirmed (reports for other domains are ignored) |
| `external:` / `ratings:` / `trust_center:` | Saved website test reports, your ratings export, the vendor's trust centre (a URL needs `external_checks: on`) |
| `next: prefill` | Pre-fill the questionnaire from the vendor's documents and the website tests |
| `prefill:` | The saved pre-fill (Claude passes it in the review step) |
| `?` | Usage card |

| If you see | Fix |
|---|---|
| `Not readable — convert first` | Run `python tools/tprm/tprm.py convert <file.xlsx>` (Claude does this automatically in Claude Code) |
| `openpyxl is not installed` | `python -m pip install openpyxl` |
| Old `.xls` file | Save it as `.xlsx` in Excel, or `python -m pip install xlrd` |
| `Policy: none found — built-in defaults` | Create `docs/vendors/_policy/policy.md` (Part 0) |
| `PC-1: policy says … regime requires …` | Your policy is weaker than a regulation you selected — Compliance decides |
