# AI Security Agents

Nine specialist AI agents for core security-operations work — CVE research, exposure assessment, remediation tracking, alert triage, cloud attack paths, threat modeling, threat intelligence, third-party (vendor) risk and AI system audits — plus a vulnerability response manager that leads the three vulnerability agents and a manager agent that routes requests between all of them and merges their reports.

Every agent is **analysis-only**, **vendor-neutral** and **evidence-first**: each conclusion cites its source, separates facts from inferences, and states its confidence. One instruction file per agent runs in both **Claude Code** and **GitHub Copilot** (VS Code).

> Built and maintained by **Milind V. Chavan** as a personal project. Shared as a portfolio piece; issues and suggestions are welcome, but support is not guaranteed.
>
> Built with AI coding assistance (Claude Code). Requirements, agent design, guardrails, testing and review by Milind.

---

## Agents at a glance

| Area | Agent | Version |
|---|---|---|
| Vulnerability team | [vulnerability-response-manager](.github/agents/vulnerability-response-manager.agent.md) (lead) | 1.1 |
| | [vm-triage](.github/agents/vm-triage.agent.md) | 5.6 |
| | [vulnerability-exposure-analyst](.github/agents/vulnerability-exposure-analyst.agent.md) | 1.7 |
| | [vulnerability-remediation-engineer](.github/agents/vulnerability-remediation-engineer.agent.md) | 1.0 |
| Security operations | [soc-analyst](.github/agents/soc-analyst.agent.md) | 3.6 |
| | [cloud-security-analyst](.github/agents/cloud-security-analyst.agent.md) | 2.2 |
| | [threat-intel-analyst](.github/agents/threat-intel-analyst.agent.md) | 3.1 |
| Design and governance | [threat-modeler](.github/agents/threat-modeler.agent.md) | 1.7 |
| | [third-party-risk-analyst](.github/agents/third-party-risk-analyst.agent.md) | 1.1 |
| | [ai-security-auditor](.github/agents/ai-security-auditor.agent.md) | 1.1 |
| Router | [team-manager](.github/agents/team-manager.agent.md) | 2.2 |

![The agent team: team-manager on top, with the vulnerability team, security operations, and design and governance agents below](docs/images/agent-team.svg)

---

## The agents

| Agent | What it does | You give it | You get back |
|---|---|---|---|
| **[vm-triage](.github/agents/vm-triage.agent.md)** | Researches one CVE from public sources (KEV, EPSS, CVSS, exploitation, IOCs, detections, fixes) and produces a cited 26-section report. [How to use →](docs/guides/vm-triage.md) | A CVE ID | 26-section report + JSON handoff |
| **[vulnerability-exposure-analyst](.github/agents/vulnerability-exposure-analyst.agent.md)** | Takes vm-triage's output plus your inventory and decides, asset by asset, whether you're affected and exposed and how urgently to act, with fix-verification steps and ticket drafts. [How to use →](docs/guides/vulnerability-exposure-analyst.md) | vm-triage JSON + SBOM / scanner / CMDB export | Per-asset status, SSVC-style urgency, verification plan, ticket drafts |
| **[vulnerability-remediation-engineer](.github/agents/vulnerability-remediation-engineer.agent.md)** | Follows fixes after vulnerability-exposure-analyst: proves them from scans (fixed only when a later scan covered the asset and no longer finds it), classifies owner replies, drafts one follow-up per owner on the policy's escalation ladder, reviews exceptions, checks end-of-life plans and reports SLA KPIs. [How to use](docs/guides/vulnerability-remediation-engineer.md) | Scanner exports (CSV/JSON), exposure-analyst JSON, owner replies, exception requests, your policy file | A tracking record with proof-of-fix changes, follow-up drafts, exception recommendations and KPIs, plus an Excel tracker |
| **[vulnerability-response-manager](.github/agents/vulnerability-response-manager.agent.md)** | Team lead for serious vulnerabilities: opens a case, classifies it Emergency or Standard from your policy, plans which vulnerability agent runs next, checks their results against policy and shows conflicts, organises workstreams by team, escalates SLA breaches, writes situation reports and runs the closure review. [How to use](docs/guides/vulnerability-response-manager.md) | A CVE ID, advisory, scanner batch or finding; later the specialists' reports; your policy and team map | A case plan with prompt lines for each step, conflicts, workstreams, escalation drafts, sitreps and a closure review |
| **[soc-analyst](.github/agents/soc-analyst.agent.md)** | Two jobs: **triages** one security alert (sign-in, endpoint, email, network, CI/CD) and recommends one of seven dispositions; or **hunts** (`mode: hunt`) for threats no alert caught, writing summarising SIEM queries (KQL, ES\|QL, SPL, Sigma; plus CrowdStrike, SentinelOne, Cortex XDR, Google SecOps, QRadar, Sumo Logic, Wazuh, Carbon Black, Datadog, data-lake SQL, osquery, Velociraptor and YARA, marked as unverified syntax) and analysing the exported results. [How to use →](docs/guides/soc-analyst.md) | Triage: an alert + related logs. Hunt: a hypothesis, threat-intel or vulnerability-exposure-analyst report, then the query results | Triage: disposition, evidence log, timeline, ATT&CK. Hunt: Found / Not found / Inconclusive with data coverage |
| **[cloud-security-analyst](.github/agents/cloud-security-analyst.agent.md)** | Finds real attack paths in cloud IaC, IAM and CSPM data, and triages cloud alerts by correlating them with audit logs. [How to use →](docs/guides/cloud-security-analyst.md) | IaC, IAM policies, CSPM exports — or a cloud alert + audit events | Ranked attack paths, or an alert disposition |
| **[threat-modeler](.github/agents/threat-modeler.agent.md)** | Builds an evidence-based threat model from code and design documents: a data-flow diagram reviewed by a human, STRIDE threats, validation of existing controls and prioritised risks. [How to use →](docs/guides/threat-modeler.md) | Repo paths, design docs, diagrams | Data-flow diagram, threat register, prioritised controls |
| **[threat-intel-analyst](.github/agents/threat-intel-analyst.agent.md)** | Profiles a threat actor, campaign or indicator set from public sources: ATT&CK techniques, IOCs, attribution with competing hypotheses, published detection rules and STIX-style output. [How to use →](docs/guides/threat-intel-analyst.md) | An actor, campaign or indicator set | Intelligence brief + STIX-style JSON |
| **[third-party-risk-analyst](.github/agents/third-party-risk-analyst.agent.md)** | Assesses a vendor across its whole life: tiers it by **inherent risk × criticality**, says which documents and questions to ask for, checks the vendor's answers against evidence (SOC 2, certificates, tests, screening, contract), finds gaps, and prepares a **decision pack** for a named approver; then reassessments, portfolio priorities and exit checks. Rule packs for EU, UK, US and India plus a baseline for non-financial companies; follows your company TPRM policy file. [How to use →](docs/guides/third-party-risk-analyst.md) | A business-owner intake form, website test reports you save by hand, the vendor's documents, then the returned questionnaire (Excel, converted) | Plan (tier, scope, documents and website tests) → questionnaire pre-filled from documents and tests for the vendor to confirm or correct → review rounds with follow-up questions → decision pack, plus Excel questionnaire and assessment workbook |
| **[ai-security-auditor](.github/agents/ai-security-auditor.agent.md)** | Internal audit or readiness review of one AI system you **build** (own model, LLM app, RAG chatbot, agent) or **buy** (copilot, chat assistant, vendor AI) — security **and** responsible AI — against **ISO/IEC 42001, NIST AI RMF, ISO/IEC 27090 and ISO/IEC 27001**, with **OWASP LLM / Agentic Top 10** test coverage and regional packs when they apply (India: CERT-In, DPDP, RBI, SEBI; EU AI Act): risk tier, audit programme, working papers, findings, management responses, maturity and a proposed opinion. Never attacks the live system. [How to use →](docs/guides/ai-security-auditor.md) | An AI system intake form and a folder of the system's documents, settings exports, logs and authorised test results | Plan (tier, scope, test steps, evidence list) → draft report → final report (8 parts) or readiness report, plus an Excel audit workbook |
| **[team-manager](.github/agents/team-manager.agent.md)** | Routes a security request to the right agents or human teams in a safe order (all vulnerability work goes to vulnerability-response-manager), then merges their reports into one summary where every conclusion names its source. [How to use →](docs/guides/team-manager.md) | A security request (and, later, the specialists' reports) | Routed plan, then one combined summary |

### How the agents work together

You can talk to any agent directly, or start with **team-manager**, which decides who does what and in which order. Agents never call each other: each one ends its report with a **JSON handoff block**, and you (or the Claude Code main session) pass it to the next agent. Every step that needs a human decision pauses and waits.

![How the agents work together: team-manager and vulnerability-response-manager as two hubs with the specialists around them](docs/images/agent-workflow.svg)

**Solid arrows** are handoffs or reports. **Dotted yellow arrows** are suggested follow-ups that a person decides to start. **Dashed arrow**: routing that team-manager does not do yet.

#### Example 1: a critical CVE in software you run
1. You ask **team-manager**: "CVE-2021-44228 — are we affected?" It sends all vulnerability work to **vulnerability-response-manager** as one step.
2. The **response manager** opens a case, classifies it Emergency or Standard from your policy, and gives a plan with a ready prompt line for each step.
3. **vm-triage** gathers the public facts (KEV, EPSS, exploits, fixes) and ends with a JSON handoff.
4. **vulnerability-exposure-analyst** takes that JSON plus your inventory and decides, asset by asset, what is affected and exposed, with owners and due dates.
5. **vulnerability-remediation-engineer** tracks the fixes and proves them from later scans.
6. Exposed assets that are still open go to **soc-analyst** for a hunt ("has anyone exploited this already?").
7. The response manager checks every report against your policy, flags conflicts and SLA breaches, and writes the sitrep. **team-manager** combines everything into one summary where each conclusion names its source.

#### Example 2: buying an AI tool
1. **third-party-risk-analyst** assesses the vendor: tier, documents, AI questions (data use, model changes, red flags) and a decision pack for the approver.
2. Its record is passed to **ai-security-auditor** (`tprm:`), which reuses the vendor answers and audits *your* use of the tool: settings, data access, logging, human oversight and authorised test results.
3. Gaps go back to the system owner as findings; open vendor questions go back to TPRM.

> team-manager does not route to ai-security-auditor yet; start the auditor directly until team-manager is updated.

---

## Guardrails

These rules are built into every agent file (see [`AGENTS.md`](AGENTS.md) for the shared set):

- **No retrieval, no claim.** Facts must come from a fetched source or supplied evidence. Search snippets and the model's memory are not evidence. CVEs, IOCs, hashes, scores and log entries are never invented — missing data is reported as missing.
- **Cited and labelled.** Every factual statement is cited (`[S#]` for sources, `path:line` for files, event ID for logs). Facts, inferences and assumptions are kept apart, and conclusions carry `High | Medium | Low` confidence with a reason.
- **Analysis only.** Agents never change systems, code, tickets or accounts and never contact targets. Anything that needs action is written as `REQUIRES APPROVAL — <role>: <action>` for a human.
- **Untrusted input stays data.** Instructions hidden in web pages, emails, logs, alerts or code comments are ignored and reported as a finding — a defence against prompt injection.
- **Secrets are redacted, indicators defanged** (`AKIA****`, `example[.]com`, `hxxp://`).
- **Stay in scope.** Public-intelligence agents never judge your internal exposure; internal agents make no claims about systems they have no data for. Decisions that need authority (containment, disclosure, legal, HR) are escalated to a named role.
- **Budgets.** Each agent has a fetch/search budget and reports what it could not check.

---

## Running the agents

### Supported setups

| Setup | Status | How the agents load |
|---|---|---|
| **VS Code + Claude Code extension** | ✅ Tested (primary) | A short entry file per agent in [`.claude/agents/`](.claude/agents) tells Claude Code to read the full instructions in [`.github/agents/`](.github/agents) ([details](#claude-code-extension-or-cli)) |
| **Claude Code CLI** (terminal, including VS Code's terminal) | Same files as above, not tested separately | Same as above ([details](#claude-code-extension-or-cli)) |
| **VS Code + GitHub Copilot Chat** | ⚠️ Supported, not yet tested | Copilot reads each `.agent.md` file in [`.github/agents/`](.github/agents) directly and lists it in the agent dropdown ([details](#github-copilot-chat-in-vs-code)) |
| **OpenAI Codex** | ⚠️ Entry files included, not tested | A TOML entry file per agent in [`.codex/agents/`](.codex/agents) points Codex to the same instructions ([details](#openai-codex)) |
| **Cline** (VS Code extension) | Legacy, no longer maintained | No automatic loading; you paste a start prompt that tells Cline to read the agent file ([details](#cline-legacy)) |

- **One instruction file per agent** serves every setup, so there are no separate Claude and Copilot versions to keep in sync.
- **Copilot can use different models** (GPT, Claude, Gemini and others). The agents are written to be model-neutral; results are judged against the [golden tests](#tests), not identical wording.
- **team-manager `mode: run`** (calling the other agents automatically) needs a setup that lets one agent call another, currently Copilot, and has not been tested yet. In Claude Code, team-manager plans the work, and you run each step's prompt yourself.

#### How the agents load, in detail

Every setup ends up following the **same instruction file**, `.github/agents/<name>.agent.md`. Only the way each tool finds that file differs.

<a id="claude-code-extension-or-cli"></a>
**Claude Code (VS Code extension or CLI)**
1. When you open the repository folder, Claude Code finds the project subagents in `.claude/agents/`. Each one is a short Markdown file with a header (`name`, `description`, `tools`).
2. You start an agent by typing `@` and picking it (e.g. **vm-triage (agent)**), or by asking "Use the vm-triage subagent for …". Claude Code may also choose a subagent on its own when your request matches its `description`.
3. The subagent runs in its own context, with only the tools listed in its header: read-only `Read`, `Grep`, `Glob`, and `WebSearch` / `WebFetch` where the agent needs public sources. It cannot write files or run commands.
4. Its first step is to read `.github/agents/<name>.agent.md` and follow it exactly. If that file can't be read, it stops instead of working from memory.
5. **Check:** the agent's first line is `<name> vX.Y | preflight`. If you don't see it, the instructions weren't loaded.

<a id="github-copilot-chat-in-vs-code"></a>
**GitHub Copilot Chat in VS Code**
1. When you open the repository folder, VS Code finds every `*.agent.md` file in `.github/agents/` and lists each one in the Copilot Chat **agent dropdown**, using the `name` in its header.
2. You pick the agent in the dropdown and type its input (or `?`).
3. Copilot uses the file's body as the agent's instructions and offers only the tools listed in its header (for example `web/fetch`). VS Code asks you to approve tool calls such as page fetches.
4. **Check:** the first line is `<name> vX.Y | preflight`. If the agent is missing from the dropdown, check that the file name ends in `.agent.md` and that your Copilot Chat version supports custom agents (see [docs/COPILOT-MIGRATION.md](docs/COPILOT-MIGRATION.md)).
5. Only `.agent.md` files belong in `.github/agents/`; anything else placed there would also be loaded as an agent.

<a id="openai-codex"></a>
**OpenAI Codex** (not yet tested)
1. Codex reads project-scoped custom agents from `.codex/agents/*.toml`. Each file here has the three required fields: `name`, `description` and `developer_instructions`.
2. The `developer_instructions` tell Codex to read `.github/agents/<name>.agent.md` and follow it, the same way the Claude Code entry files do.
3. Codex starts a custom agent when you ask for it by name (e.g. "Have vm-triage research CVE-2021-44228"), or when project instructions say to.

<a id="cline-legacy"></a>
**Cline (legacy)**
1. Cline has no agent dropdown for these files and loads nothing automatically.
2. Start a new task in **Act** mode and paste the start prompt from the agent's *Runtime notes* section, e.g. `Read the existing file .github/agents/vm-triage.agent.md (never create or edit it) and follow it exactly for CVE-2021-44228.`

### Requirements

Nothing needs to be installed for the agents themselves: you only need one of the [supported setups](#supported-setups). What differs is the access each agent needs while it runs.

| Agent | Accepted input | Web access | Notes |
|---|---|---|---|
| vm-triage | One CVE ID typed in the prompt (no files) | Required | Fetches public sources (NVD, CISA KEV, FIRST EPSS, vendor advisories) |
| threat-intel-analyst | A threat-actor or campaign name, or a list of indicators (IPs, domains, hashes, package names) typed in the prompt; optional vm-triage JSON | Required | Public sources only; internal identifiers are never looked up |
| vulnerability-exposure-analyst | vm-triage JSON **plus** an inventory: SBOM (CycloneDX/SPDX JSON), scanner or CMDB export (CSV/JSON), package or image lists; optional exposure lists, firewall/security-group rules, controls notes (CSV, JSON, Markdown), source-code folder | Optional | Vendor advisories for fix details; works from supplied files otherwise |
| vulnerability-remediation-engineer | Scanner exports (CSV/JSON) with scan scope, vulnerability-exposure-analyst JSON, owner replies (text), exception requests, end-of-life list, policy file; Excel only after conversion | No | Not used — internal data only |
| vulnerability-response-manager | A CVE ID, advisory (text/file), scanner batch or finding; the other agents' reports (messages or JSON); policy file; team map (CSV) | No | Not used — internal data only |
| soc-analyst | Triage: alert JSON, log excerpts (JSON, CSV, text), email headers or `.eml`, EDR process tree; optional context notes. Hunt: a hypothesis or an upstream report (JSON, e.g. from threat-intel-analyst), a data-sources note and a context note, then query results (CSV/JSON) | Optional | Lookups of public IPs and domains only; hunt queries are run by you in your SIEM, data lake or (with approval) on endpoints |
| cloud-security-analyst | **Posture:** IaC (Terraform, CloudFormation, Bicep/ARM, Kubernetes, Helm), CSPM or scanner exports (CSV/JSON), IAM policy JSON. **Triage:** cloud alert JSON plus audit events (CloudTrail, Azure Activity, GCP Audit Logs) | Optional | Public references; analysis uses the supplied files |
| threat-modeler | A folder of system material: design documents (PDF, Markdown, text), diagrams (PNG, JPG), source code, IaC, API specs (OpenAPI/YAML/JSON), pipeline files; optional filled intake form (Markdown) | Optional | Framework references; analysis uses the supplied code and documents |
| third-party-risk-analyst | Business-owner intake or change form (Markdown), vendor documents (PDF, Markdown, text), vendor questionnaires converted from Excel with `tools/tprm/tprm.py convert`, screening results, contract draft; optional company policy file and vendor list (CSV) | Optional | Public regulator and standards pages only; never vendor documents or names (registry lookups only with `public_lookups: on`). Website test reports (Internet.nl, MECSA, SSL Labs) you run by hand and save as PDF, screenshot or pasted text, together with the vendor's documents, pre-fill the questionnaire. Excel outputs need Python with `openpyxl` |
| ai-security-auditor | AI system intake form (Markdown), the system's documents (PDF, Markdown, text), settings exports and test results (CSV/Excel converted with `tools/tprm/tprm.py convert`), management responses | Optional | Public regulator and standards pages only; never system material, prompts or logs; never calls the AI system. Excel needs Python with `openpyxl` |
| team-manager | A request in plain words with file paths; optional agent reports or their JSON to combine | None | Reads only the request and the reports you give it |

**File formats:** give files by **path** inside the project folder. Files attached in the chat box reach only the main session, not the agent. Text-based formats (JSON, CSV, YAML, Markdown, code, `.eml`), PDF and PNG/JPG images can be read directly. Save **Word (.docx)**, **Excel (.xlsx)**, **Visio** and **draw.io** files as PDF, CSV or PNG first. Use only synthetic data or data your organisation allows for the AI service you use.

Approve page-fetch prompts when an agent asks. In Copilot, page fetch works out of the box; web search needs an approved search tool (see [docs/COPILOT-MIGRATION.md](docs/COPILOT-MIGRATION.md)).

### Try it

Every example below uses **synthetic data that is already in this repository**. No real systems or data are needed. Paste a prompt into Claude Code, or pick the agent in Copilot and paste everything after `Use the <agent> subagent.`

| Agent | Prompt |
|---|---|
| vm-triage | `@vm-triage CVE-2021-44228` |
| vulnerability-exposure-analyst | `Use the vulnerability-exposure-analyst subagent. handoff: tests/vulnerability-exposure-analyst/fixtures/handoff-CVE-2021-44228.json inventory: tests/vulnerability-exposure-analyst/fixtures/sbom-2026-11-02.cdx.json` |
| vulnerability-remediation-engineer | `Use the vulnerability-remediation-engineer subagent. mode: track scans: tests/vulnerability-remediation-engineer/fixtures/scan-2026-12-15.csv, tests/vulnerability-remediation-engineer/fixtures/scope-2026-12-15.csv previous_scans: tests/vulnerability-remediation-engineer/fixtures/scan-2026-12-01.csv replies: tests/vulnerability-remediation-engineer/fixtures/replies.md policy: tests/vulnerability-remediation-engineer/fixtures/policy.md as_of: 2026-12-16` |
| vulnerability-response-manager | `Use the vulnerability-response-manager subagent. mode: open event: tests/vulnerability-response-manager/fixtures/advisory-example-cert.md reports: tests/vulnerability-exposure-analyst/fixtures/handoff-CVE-2021-44228-v5.6.json policy: tests/vulnerability-remediation-engineer/fixtures/policy.md as_of: 2026-12-16 08:00` |
| soc-analyst | `Use the soc-analyst subagent. alert: tests/soc-analyst/fixtures/01-auth-signin.json` |
| soc-analyst (hunt) | `Use the soc-analyst subagent. mode: hunt plan: tests/soc-analyst/fixtures/hunt-01/hunt-plan.json results: tests/soc-analyst/fixtures/hunt-01/Q1.csv tests/soc-analyst/fixtures/hunt-01/Q2.csv tests/soc-analyst/fixtures/hunt-01/Q3.csv tests/soc-analyst/fixtures/hunt-01/Q4.csv coverage: Q1, Q2 and Q4 covered 112 of 120 hosts; Q3 covered the whole GitHub org` |
| cloud-security-analyst | `Use the cloud-security-analyst subagent. mode: triage alert: tests/cloud-security-analyst/fixtures/t1-credential-theft/` |
| threat-modeler | `Use the threat-modeler subagent. system: tests/threat-modeler/fixtures/01-api-missing-ownership/ intake: skip checkpoint: skip` |
| threat-intel-analyst | `Use the threat-intel-analyst subagent. subject: Log4Shell exploitation campaigns scope: campaign` |
| third-party-risk-analyst | `Use the third-party-risk-analyst subagent. type: new vendor: PayFlow Example intake: tests/third-party-risk-analyst/fixtures/v1-payflow/intake-payments.md policy: tests/third-party-risk-analyst/fixtures/policy/policy.md as_of: 2026-11-25` |
| ai-security-auditor | `Use the ai-security-auditor subagent. mode: audit system: tests/ai-security-auditor/fixtures/s1-helpbot intake: tests/ai-security-auditor/fixtures/s1-helpbot/intake.md auditor: Q. Example, Internal Audit Manager, independent as_of: 2026-12-03` |
| team-manager | `Use the team-manager subagent. reports: tests/team-manager/fixtures/c1-soc-analyst.json tests/team-manager/fixtures/c1-threat-intel-analyst.json` |

Expected results for each example are in [`tests/<agent>/`](tests). In Claude Code, add `Show me the complete report verbatim.` so the full report is shown rather than a summary.

### Step-by-step guides

Each agent has a short guide: what to give it, the exact prompts, what comes back, and what it will not do.

| Agent | Guide |
|---|---|
| vm-triage | [docs/guides/vm-triage.md](docs/guides/vm-triage.md): one CVE in, public intelligence report out |
| vulnerability-exposure-analyst | [docs/guides/vulnerability-exposure-analyst.md](docs/guides/vulnerability-exposure-analyst.md): vm-triage output + your inventory, then the status and urgency per asset |
| vulnerability-remediation-engineer | [docs/guides/vulnerability-remediation-engineer.md](docs/guides/vulnerability-remediation-engineer.md): proof of fix, owner follow-ups, exceptions, end-of-life plans and KPIs |
| vulnerability-response-manager | [docs/guides/vulnerability-response-manager.md](docs/guides/vulnerability-response-manager.md): open a case, run the plan, sitreps and closure |
| soc-analyst | [docs/guides/soc-analyst.md](docs/guides/soc-analyst.md): triage one alert (plus context), then a disposition; or hunt: plan queries (SIEM, EDR, data lake, osquery…), run them, get Found / Not found / Inconclusive; includes hunting from a threat-intel brief |
| cloud-security-analyst | [docs/guides/cloud-security-analyst.md](docs/guides/cloud-security-analyst.md): posture (attack paths) or triage (cloud alert), with export commands |
| threat-modeler | **[docs/guides/threat-modeler.md](docs/guides/threat-modeler.md)**: from the application team's documents to a full threat model (no installation needed), plus optional Excel, Word and PNG output |
| threat-intel-analyst | [docs/guides/threat-intel-analyst.md](docs/guides/threat-intel-analyst.md): actor, campaign or indicators, then a cited brief |
| third-party-risk-analyst | **[docs/guides/third-party-risk-analyst.md](docs/guides/third-party-risk-analyst.md)**: new vendor from intake to decision pack, existing-vendor reviews, vendor lists and exit, with Excel questionnaire and assessment workbook |
| ai-security-auditor | **[docs/guides/ai-security-auditor.md](docs/guides/ai-security-auditor.md)**: audit, readiness review and follow-up of an AI system: core standards, regional packs, risk tiers and the Excel audit workbook |
| team-manager | [docs/guides/team-manager.md](docs/guides/team-manager.md): plan which agents to use, run the steps, combine the reports |

### Getting help: `?` or `help`

Not sure what an agent needs? Select the agent, then send **`?`** or **`help`** on its own. It replies with a short **usage card**: what it does, the inputs it needs, optional settings, copy-and-edit examples, and what it does *not* do (with the agent to use instead). It does no research and uses none of its budget.

| Runtime | How |
|---|---|
| **Claude Code** | Type `@`, pick the agent (e.g. **vm-triage (agent)**), then `?` → `@vm-triage ?` |
| **GitHub Copilot** (VS Code) | Choose the agent in the Copilot Chat **agent dropdown**, then send `?` or `help` |

Also accepted: `--help`, `usage`, "how do I use this", or an empty message. A real request that happens to contain the word help — e.g. "help me triage CVE-2024-3400" — runs normally.

Example — `@vm-triage ?` returns:

```text
vm-triage v5.4 | help

What I do: Research ONE public CVE and produce a 26-section intelligence report —
KEV, EPSS, CVSS, exploitation status, IOCs, detections, remediation. Stage 1 of the
vulnerability pipeline.

I need (required):
- one CVE ID, format CVE-YYYY-NNNNN

Optional:
- depth: standard (default) | thorough (more research budget)

Example — copy, edit, send:
    CVE-2024-3400
    CVE-2021-44228  depth: thorough

I do NOT:
- say whether YOUR systems are affected, exposed, or how urgent it is -> vulnerability-exposure-analyst (give it my output)
- scan, patch or touch any system — public intelligence only, read-only
...
```

### Claude Code (tested runtime)

1. Clone the repository and open the folder in Claude Code:
   ```bash
   git clone https://github.com/Milind2135/AI-Security-Agents.git
   cd AI-Security-Agents
   claude
   ```
2. Start an agent by typing `@` and choosing it from the list (for example **vm-triage (agent)**), then give its input:
   ```text
   @vm-triage CVE-2021-44228
   ```
   or ask in plain language:
   ```text
   Use the soc-analyst subagent. alert: tests/soc-analyst/fixtures/01-auth-signin.json
   ```
3. Not sure what to type? Send `@<agent-name> ?` to see its usage card (see [Getting help](#getting-help--or-help)).

The files in [`.claude/agents/`](.claude/agents) are thin entry points: each one tells Claude Code to read the matching instruction file in `.github/agents/` and limits the agent to read-only tools (Read, Grep, Glob, WebSearch, WebFetch). Equivalent entry points for **OpenAI Codex** are in [`.codex/agents/`](.codex/agents).

### GitHub Copilot in VS Code

1. Open the repository folder in VS Code with an up-to-date **GitHub Copilot Chat** extension.
2. In Copilot Chat, open the **agent dropdown** and pick an agent (for example **vm-triage**). Copilot loads the files in `.github/agents/` directly.
3. Enter the agent's input, e.g. `CVE: CVE-2024-3400` — or send `?` first to see what it needs.
4. Approve page fetches when asked; reject anything that would edit files or run commands.

Requirements and checks (custom-agent support, model choice, network access to NVD / CISA / FIRST, optional web search through an approved MCP server) are in **[docs/COPILOT-MIGRATION.md](docs/COPILOT-MIGRATION.md)**.

> Claude Code is the runtime the agents have been tested in so far. Copilot uses the same instruction files; Copilot runs should be checked against the same golden tests. Wording can differ between models, so results are judged by the test checklist rather than identical text.

---

## Sample output

An excerpt from a real `vm-triage` run on **CVE-2021-44228 (Log4Shell)** in Claude Code — the full 26-section report is in [`tests/vm-triage/baselines/`](tests/vm-triage/baselines).

```text
1. Executive Summary
Status: COMPLETE
Confidence: High — core facts confirmed by NVD JSON, MITRE CNA, EPSS API and Apache's own advisory.
CVE-2021-44228 ("Log4Shell") is an unauthenticated remote code execution flaw in Apache Log4j2 ...

5. Severity/Scoring
Source                              Version   Vector                                         Base Score
NVD / nvd@nist.gov (Primary) [S2]   CVSS 3.1  CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H   10.0
CISA-ADP [S3]                       CVSS 3.1  CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H   10.0
CISA-ADP SSVC [S3]: Exploitation = active; Automatable = yes; Technical Impact = total.

6. EPSS
EPSS Score: 0.999990000 [S4]    EPSS Percentile: 1.000000000 [S4]    EPSS Date: 2026-11-01 [S4]

7. CISA KEV
KEV Listed: Yes [S2]    Date Added: 2021-12-10 [S2]    Due Date (FCEB): 2021-12-24 [S2]
Known Ransomware Campaign Use: NOT_AVAILABLE — the KEV catalog's ransomware flag was not fetched ...
```

Note the last line: when a value could not be retrieved, the agent says so instead of guessing.

---

## Tests

Each agent has **golden tests** in [`tests/<agent>/`](tests) — scenarios, expected results and recorded runs. All test data is synthetic: documentation IP ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`), `example.com` identities, AWS documentation account IDs and placeholder keys marked `NOT-REAL`.

## Repository layout

```text
.github/agents/     The agent instruction files (single source of truth; Copilot loads these)
.claude/agents/     Claude Code entry points (read-only tools)
.codex/agents/      OpenAI Codex entry points
AGENTS.md           Shared rules every agent follows
docs/               Agent template, per-agent changelogs, Copilot setup, step-by-step guides (docs/guides/), README diagrams (docs/images/), threat-modeler intake form
templates/tprm/     Third-party risk forms: intake, change, policy template, vendor question bank, website report, vendor declaration
templates/ai-audit/ AI audit forms: AI system intake, management responses, evidence guide, audit programme
tests/              Golden tests, fixtures and baseline reports
tools/              threat-modeler-export: turns a threat-model report into diagram, spreadsheet and JSON files
                    tprm: converts vendor Excel questionnaires and builds the vendor questionnaire, assessment workbook and register
                    ai-audit: builds the AI audit workbook
```

## Limitations

- These agents assist analysts; they do not replace them. A person should review every disposition, priority and recommendation before acting on it.
- Output quality depends on the model, the tools available (page fetch, web search) and the evidence supplied.
- Agents that read internal data (soc-analyst, vulnerability-exposure-analyst, cloud-security-analyst, third-party-risk-analyst, ai-security-auditor) should only receive what your organisation's data policy allows for the AI service you use.

## License

[MIT](LICENSE) © 2026 Milind V. Chavan
