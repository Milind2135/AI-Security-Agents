# soc-analyst: how to use it

soc-analyst has **two jobs**: **triage** (default), described first, and **[hunt mode](#hunt-mode)**, further down.

In triage, soc-analyst triages **one security alert**, or a small group of alerts that may be one incident: sign-in, endpoint / EDR, email or phishing, network, CI/CD. It builds an evidence log and timeline, weighs the benign and malicious readings, and recommends **one of seven dispositions** with confidence and next steps. **You** confirm or override the decision.

Agent instructions: [`.github/agents/soc-analyst.agent.md`](../../.github/agents/soc-analyst.agent.md) · Tests: [`tests/soc-analyst/`](../../tests/soc-analyst)

> **Data rule:** alerts and logs contain user names, hosts and internal IPs. Use them only with an AI service your organisation has approved, keep them in `incidents/<case>/` (git-ignored), and never include passwords, tokens or session cookies.

## What you need

| Input | Required | What to give |
|---|---|---|
| `alert:` | Yes | Alert JSON exported from your EDR or SIEM, a log excerpt, email headers or the `.eml` file, a process tree |
| Related events | Recommended | Events for the same user / host / IP around the alert time (about ±24 hours), exported from your SIEM |
| `context:` | Recommended | A short notes file: VPN and office IP ranges, known allowlists, change tickets, known admin tasks, asset criticality, time zone |
| `category:` | Optional | `auth`, `endpoint`, `cloud`, `email`, `network`, `cicd`, `other` (detected automatically if left out) |

No installation needed. Web access is optional: only **public** IPs and domains are looked up, never internal ones.

**Why context matters:** without it, the agent cannot tell "admin logging in from the office VPN" from "attacker logging in from somewhere new". A short context file often turns an `UNDETERMINED` into a confident answer.

Example `incidents/<case>/context.md`:

```markdown
Office and VPN ranges: 198.51.100.0/24 (VPN), 192.0.2.0/24 (office)
Time zone: Europe/London
Known admin tasks: patching every Tuesday 22:00-23:00
Change tickets: CHG-1042 firewall change 2026-11-18 09:30-11:00 UTC
Critical assets: payroll server, domain controllers
```

## Steps (Claude Code chat)

**1. Put the alert and context in a case folder**, e.g. `incidents/<case>/alert.json` and `incidents/<case>/context.md`. Save files in the folder, not in the chat box.

**2. Run it:**

```text
Use the soc-analyst subagent. alert: incidents/<case>/alert.json context: incidents/<case>/context.md Show me the complete report verbatim.
```

Two alerts that may be one incident (e.g. EDR and SIEM):

```text
Use the soc-analyst subagent. alert: incidents/<case>/crowdstrike.json incidents/<case>/elastic.json context: incidents/<case>/context.md These may be one incident. Show me the complete report verbatim.
```

**3. Read the disposition:**

| Disposition | Meaning |
|---|---|
| CONFIRMED INCIDENT — ESCALATE NOW | Malicious and successful; escalate immediately |
| PROBABLE MALICIOUS — ESCALATE | Most likely malicious; escalate |
| MALICIOUS BLOCKED — CLOSE | Malicious, but blocked with no further impact |
| AUTHORISED ACTIVITY — CLOSE | Matches positive evidence of authorisation (ticket, known automation) |
| BENIGN — CLOSE | Not malicious |
| SUSPICIOUS — INVESTIGATE | Not enough to decide; specific next checks listed |
| UNDETERMINED — ESCALATE | Evidence missing or conflicting; escalate for a human decision |

The report (12 sections + JSON) also gives the evidence log, timeline, findings, ATT&CK techniques, indicators, gaps, next steps marked `REQUIRES APPROVAL`, and an escalation or closure record.

**4. (Optional) Save it:**

```text
Save the complete soc-analyst report above verbatim to incidents/<case>/report-soc-analyst.md
```

Other agents can use it: e.g. [team-manager](team-manager.md) combines it with other reports.

## What it will not do

- Isolate hosts, reset passwords or block anything: it recommends, you approve
- Open suspicious links or attachments
- Look up internal IPs, hostnames or user names on the web
- Deep cloud alert analysis → [cloud-security-analyst](cloud-security-analyst.md); one CVE → [vm-triage](vm-triage.md)

## How it weighs bad addresses and names (indicators)

Alerts and threat-intel lists contain "bad" IP addresses, domains and file hashes (indicators). They are not all equally reliable, so the agent gives each match a level and uses it like this:

| Level | Example | What the agent does with it |
|---|---|---|
| **High** | The source rates it High and it points to the attacker only, e.g. the hash of a known malicious file | Enough on its own to call something malicious |
| **Medium** | "Probably bad", or the source gives no rating | Checks first whether it is normal in your company (other hosts, approved destinations in your `context:` note) or whether the same host also shows malicious behaviour; without that it stays `SUSPICIOUS — INVESTIGATE` |
| **Low** | A server talked to an AI service, a cloud or CDN address, a VPN or proxy provider | Background information only, **even if the list calls it High**: many normal companies use these |
| **Stale** | An IP address last reported more than 90 days ago, or past the list's review date | History only: attackers rent addresses and give them back, so someone innocent may use it now |

The agent can lower a level, never raise it. You see the level and the reason in the **Indicators** section of the report (triage) or beside each IOC in the hunt plan. Tip: list your approved destinations (e.g. the AI services your company uses) in the `context:` note so they are recognised as normal.

## Does it say "likely agentic attack"?

Yes, when it sees the signs. Attackers now use **AI agents** that plan an attack and run real hacking tools very fast. Every report has an **Attack style** line next to the disposition, based on these signs:

| Sign | In simple words |
|---|---|
| A | An AI coding tool on a computer starts hacking tools (e.g. a network scanner) |
| B | A server with no reason to use AI suddenly talks to an AI service |
| C | The same address both reads your website like a robot and attacks it |
| D | One website is attacked from 10+ different addresses that keep changing |
| E | A server contacts a special "test" website attackers use to check that a hidden attack worked |
| F | A server connects back to the address that just attacked it |
| G | Passwords or keys used faster than a human could (e.g. 3 accounts in 1 second) |
| H | Many failures, then a sudden success and a quick move to something new |

| Attack style | When |
|---|---|
| **Likely agentic attack** | Sign A, or sign B or C plus one of D–H |
| **Automated attack — AI involvement not shown** | Two or more of D–H, but no A–C (ordinary scripts and botnets look like this too) |
| **No agentic signs seen** | Data was checked; not enough signs |
| **Not assessed** | No data to check any sign |

Important:
- The attack style says **how** the attack was run, not **whether** it is malicious. The disposition (e.g. `PROBABLE MALICIOUS — ESCALATE`) is still decided by the evidence alone.
- A sign does not count if your `context:` note shows it is normal, e.g. approved AI services, an authorised scan, or a service account that always runs fast. List these in your note.
- With an agentic or automated attack style, the report reminds you that the attacker can move within minutes, so containment decisions are urgent. You still approve every action.
- The thresholds (10 addresses, 3 accounts in 10 seconds, etc.) are starting defaults. Give your own in the prompt or `context:` note if they don't fit your environment.

## Speed, robustness and AI keys

**Speed.** Humans are slow; automated attacks are fast. The report shows:
- the time between steps (a *Gap* column in the timeline);
- how many accounts or computers one source touched in 1 and 10 minutes;
- **Compressed timeline: Yes** when the attacker moves through 3 or more attack stages within 15 minutes, or starts hands-on activity within 5 minutes of getting in.

Like the attack style, speed shows **how** an attack ran, not **whether** it is malicious, but it adds an "act quickly" note to the next steps.

**Robustness (hunts).** Each hunt query is labelled by how easily an attacker can dodge it:

| Label | Looks for | Attacker dodges it by |
|---|---|---|
| **Fragile** | A file hash, one IP or domain, a tool name | Changing a name or value (seconds) |
| **Moderate** | A port, browser name, install path | Changing a setting |
| **Robust** | A behaviour: which program starts which, sequence, speed, data movement | Changing how the attack works (hard) |

The agent adds at least one Moderate or Robust query per hypothesis where your data allows. "Not found" from Fragile queries only means "these exact values were not seen".

**AI keys.** Keys for AI services (e.g. AI model API keys) and AI tool login tokens are treated like passwords: hidden as `[REDACTED]` in reports, and theft or unusual use is a credential incident. Rotating them is a recommendation you approve.

## Hunt mode

Triage answers "is this alert real?". **Hunt mode** answers "is anything bad hiding that **no alert** caught?", e.g. "were we breached by this CVE?", "are other hosts affected?", "is this campaign in our network?".

> **A hunt takes two prompts.**
> 1. **Ask for a hunt** → you get a **hunt plan** with ready-to-run queries, and the agent stops.
> 2. **Run the queries in your SIEM**, save the results in the hunt folder, and reply **`results ready`** (with coverage notes) → you get the **hunt result**.
>
> One prompt is enough only with a **LIVE** SIEM / EDR connection (the agent runs the queries itself), or when **repeating** a hunt with results you already have (`mode: hunt plan: <saved plan> results: Q1.csv …`).

The agent **writes the queries; you run them**: in your SIEM or EDR, in a data lake for older logs, or (with the endpoint team's approval) with osquery / Velociraptor on live machines. Then you give back the results. It never needs all your logs: every query **counts and groups** in the SIEM (rarest first) and returns at most **200 rows**.

### What you need

| Input | Required | What to give |
|---|---|---|
| `mode: hunt` | Yes | Switches from triage to hunting |
| Starting point (one) | Yes | `hypothesis:` (plain words), `intel:` (threat-intel-analyst JSON), `vuln:` (vulnerability-exposure-analyst JSON), `escalation:` (an escalated soc-analyst report), or `baseline:` ("what is unusual in PowerShell use on servers") |
| `siem:` | Recommended | Your platform or query language (default: `sigma`, vendor-neutral). See the table below. |
| `sources:` | Recommended | A note listing which logs you have, their table/index and field names, and 5–10 sample rows each. Without it, queries use generic field names marked `ADJUST FIELD NAMES`. |
| `scope:` / `window:` | Recommended | What's in scope **with a count** (e.g. `developer hosts (120)`) and the time range (default: last 30 days) |
| `context:` | Recommended | What's normal: admin tools, VPN ranges, service accounts |

**Supported platforms (`siem:`)**

| Support | Platforms (value to type) |
|---|---|
| **Main**: queries written directly | Microsoft Sentinel / Defender (`kql`), Elastic (`esql`), Splunk (`spl`), vendor-neutral Sigma (`sigma`) |
| **Extended**: query marked `SYNTAX UNVERIFIED — test in your console first`, plus a Sigma version to cross-check | CrowdStrike Falcon (`crowdstrike` / `cql`), SentinelOne (`sentinelone`), Palo Alto Cortex XDR (`cortex` / `xql`), Google SecOps / Chronicle (`chronicle` / `udm`), IBM QRadar (`qradar` / `aql`), Sumo Logic (`sumo`), Wazuh (`wazuh`), Carbon Black (`carbonblack`), Datadog (`datadog`) |
| **Data lakes** (Extended): SQL; often holds **older logs** beyond your SIEM retention | AWS Security Lake + Athena, Snowflake, Databricks, BigQuery (`sql: athena`, `sql: snowflake`, …) |
| **Endpoint state and files** (Extended): read-only, run on live machines **only with approval** of the endpoint / IR team; shows what is there **now**, not history | osquery (`osquery`), Velociraptor (`vql`), YARA file scans (`yara`) |

**Other data worth hunting in** (list them in your sources note; most are searched through your SIEM): identity (Entra ID / AD, Okta), Windows / Linux OS logs (Security events, Sysmon, auditd), email security, firewall / proxy / DNS, NDR (e.g. Zeek), cloud audit logs, SaaS audit logs (GitHub, Google Workspace, M365), VPN / PAM, DLP / CASB / WAF, Kubernetes audit.

**Hunting an old campaign?** If the hunt window is older than your SIEM retention, the agent says so and suggests a data-lake (`sql`) query for archived logs, or an `osquery` query to check what is still installed today.

For Extended platforms, always test the query in your console before relying on a "no results". The Sigma version can be converted with the official [sigma-cli](https://github.com/SigmaHQ/sigma-cli) and your platform's backend.

### Do I need an API integration with my SIEM or EDR?

**No. An integration is optional.** The agent works fully without one; an integration only saves you copy-and-paste work.

| | **Without integration (OFFLINE, default)** | **With integration (LIVE, optional)** |
|---|---|---|
| How it works | The agent writes the queries, **you** run them in your SIEM or EDR console and export the results (CSV/JSON) | The agent runs the queries **itself** through a connected tool and reads the results directly |
| Setup | Nothing | A **read-only** API connection (an MCP server) to your SIEM or EDR, with read-only credentials |
| Approvals | Only for using the AI service with your data | Also **security and IT approval** to connect the AI to the SIEM/EDR, plus an API account |
| Effort per hunt | You run 3–6 queries and save the result files | One prompt |
| Risk | Lowest: you see and control every query and result | Higher: the AI queries live data, so read-only access and limits are essential |

**Adding LIVE later**
1. Get an **MCP server** for your platform; many SIEM and EDR vendors and communities publish one (check your vendor's documentation).
2. Create **read-only API credentials**: a dedicated account that can only search, never isolate, block or change anything.
3. Add the tool:
   - **Claude Code:** add it to the `tools:` line in `.claude/agents/soc-analyst.md`.
   - **Copilot:** add it to the agent's `tools:` and to `.vscode/mcp.json`, with the API key entered at runtime via `${input:…}`; never save keys in the repository.
4. The agent's own safety checks still apply:
   - it refuses any tool that can change, delete, isolate or block, and falls back to OFFLINE;
   - every query is time-bounded and limited to 200 rows;
   - at most 10 queries per hunt (20 with `depth: thorough`);
   - Claude Code and Copilot ask your permission before each tool call.

**Recommendation:** start **OFFLINE**. You need no integration, and you see every query before it runs, which is also the best way to learn what the agent does. Consider LIVE only after a few hunts, with your security team's approval. The agent's first line always shows which one it is using (`data access: OFFLINE` or `LIVE`).

### Before your first hunt: write two short notes (one-time)

The agent writes queries for **your** environment, so it needs to know what logs you have and what is normal for you. Write these two notes once, keep them in `incidents/` (git-ignored), and reuse them for every hunt. Only the hypothesis changes each time.

**1. Data sources note (`sources:`): what logs you have**

| Put in it | Where to find it |
|---|---|
| Your SIEM / EDR platform and query language | You know it (e.g. Elastic, Sentinel, Splunk, CrowdStrike) |
| Which logs are collected, with their **index / table names** | Elastic: *Discover* → index patterns. Sentinel: the *Tables* list in Logs. Splunk: indexes / sourcetypes. |
| **Field names** for the key data (host, user, process, command line, IP, domain) | Open one event of each type and copy its field names, or export 5–10 sample events with sensitive values removed |
| **Coverage**: how many machines send these logs | EDR console (hosts with the sensor) and CMDB / asset list (total machines) |
| **Approved outbound destinations** (e.g. package registries, code hosting, update servers) | Network / proxy team, developer tooling owners |
| **Identity mapping**: how a device account relates to a sign-in name (e.g. `j.doe` on a laptop = `j.doe@example.com`) | IAM team |
| **Known telemetry limits** (e.g. file reads not recorded, no DNS logs) | Your EDR / SIEM documentation |

Example `incidents/notes/sources.md`:

```markdown
Platform: Microsoft Sentinel (KQL). Time zone: UTC.
EDR process events: DeviceProcessEvents — DeviceName, AccountName, FileName, ProcessCommandLine, InitiatingProcessFileName
EDR network events: DeviceNetworkEvents — DeviceName, RemoteIP, RemoteUrl, RemotePort
Sign-ins: SigninLogs — UserPrincipalName, IPAddress, Location, ResultType
Coverage: 1,180 of 1,250 laptops have Defender for Endpoint; servers 300 of 310. Developer laptops (lap-04xx): 142 of 150 onboarded.
Approved destinations for node/npm: registry.npmjs.org, github.com, githubusercontent.com, nodejs.org.
Identity mapping: device AccountName j.doe = UPN j.doe@example.com.
Limits: DeviceFileEvents records created/modified/renamed/deleted files, not reads; no DNS or proxy logs.
```

A complete synthetic example (Elastic) is in [`tests/soc-analyst/fixtures/hunt-01/sources.md`](../../tests/soc-analyst/fixtures/hunt-01/sources.md).

**2. Context note (`context:`): what is normal for you**

| Put in it | Usually from |
|---|---|
| VPN and office IP ranges | Network team |
| Admin and IT tools normally used (e.g. remote-admin tools, software deployment) | IT / desktop team |
| Service accounts and what they do | IAM / platform team |
| Change windows, pentests, known noisy sources | Change calendar, SOC wiki |
| Critical assets (domain controllers, payment servers) | CMDB / asset owners |

Example `incidents/notes/context.md`:

```markdown
VPN range: 198.51.100.0/24. Office: 192.0.2.0/24. Time zone: Europe/London.
IT uses remote-admin tool X and software-deployment tool Y on all laptops.
Service accounts: svc-backup (nightly backups 01:00–03:00), ci-bot (CI/CD only).
Change window: Tuesdays 22:00–23:00. Pentest scheduled 2026-12-01 to 2026-12-05.
Critical assets: domain controllers dc-01, dc-02; payroll server pay-01.
```

A synthetic example is in [`tests/soc-analyst/fixtures/hunt-01/context.md`](../../tests/soc-analyst/fixtures/hunt-01/context.md).

**Save the notes inside your project folder** (e.g. `incidents/notes/`), not just in Downloads: the agent can only read files in the project. If the files are missing, Claude stops and asks rather than guessing.

**No notes yet?** The agent still works: it uses generic field names marked `ADJUST FIELD NAMES`, and you fix them before running the queries. Writing the notes once saves that work every time.

> **Data rule:** use real environment details only with an AI service your organisation has approved; keep the notes in `incidents/` (never in the public repository); never put passwords, keys or customer data in them.

### What each part of the hunt prompt means

| Part | Meaning | Why it matters |
|---|---|---|
| `mode: hunt` | Hunt instead of triaging an alert | Switches the job |
| `hypothesis: …` | What you suspect, in plain words | Each hunt tests a suspicion |
| `siem: esql` | Your platform or query language | A Splunk search won't run in Elastic |
| `sources: <file>` | Your data sources note | Real index and field names; what you can't see (e.g. hosts without EDR) |
| `context: <file>` | Your context note | Normal activity isn't flagged as suspicious |
| `scope: developer and build hosts (120)` | Where to look, **with a count** | The count lets the agent state coverage (e.g. "112 of 120 = 93%") |
| `window: last 30 days` | How far back to search | Limits the queries |


### Steps (Claude Code chat)

**1. Ask for a hunt plan**

```text
Use the soc-analyst subagent. mode: hunt hypothesis: a malicious npm package is stealing developer credentials siem: esql sources: incidents/notes/sources.md context: incidents/notes/context.md scope: developer and build hosts (120) window: last 30 days
```

To try it with the synthetic test data instead, use `sources: tests/soc-analyst/fixtures/hunt-01/sources.md context: tests/soc-analyst/fixtures/hunt-01/context.md`.

Or start from another agent's output; see [Hunting from another agent's report](#hunting-from-another-agents-report) below.

You get a **hunt plan** (`soc-analyst vX.Y | hunt plan`): up to 3 hypotheses, each with an **ABLE** table (Actor, Behaviour, Location, Evidence), a data check, and **ready-to-run queries**. Each query comes with *what a hit means*, *what no hit means* and the file name to export to (`Q1.csv`, …). Claude saves the plan as `hunt-plan.md` in the hunt folder.

**2. Run the queries in your SIEM.** Export each result as `Q1.csv`, `Q2.csv`, … into the hunt folder Claude names, `incidents/hunts/<hunt ID>/` (it also holds `hunt-plan.md`; keep your reusable notes separately in `incidents/notes/`). Note **how many of the in-scope hosts or users each query covered** (e.g. "112 of 120 hosts; 8 have no EDR").

**3. Send the results** (Claude Code chat):

```text
results ready — Q1, Q2 and Q4 covered 112 of 120 hosts (8 build servers have no EDR); Q3 covered the whole GitHub org
```

Claude passes the plan and your files to the agent. (Without Claude's help, or in a new chat: `Use the soc-analyst subagent. mode: hunt plan: <the plan's JSON or file> results: Q1.csv Q2.csv … coverage: …`.)

**4. Read the hunt result** (`soc-analyst vX.Y | hunt result`), saved as `hunt-result-<date>.md`. Each hypothesis gets one result:

| Result | Meaning |
|---|---|
| **FOUND** | The results show the suspected behaviour or indicator on named hosts or users: escalate, and triage each host |
| **NOT FOUND** | Every query ran, nothing matched, **and at least 90% of the scope was covered**. Always stated with what was searched, e.g. "not found in 30 days of EDR data on 112 of 120 hosts" |
| **INCONCLUSIVE** | Leads that need a second look, a query that failed or wasn't run, a results file too large, or coverage below 90% (or unknown) |

The report also gives coverage per hypothesis, follow-up (pass-2) queries for the few suspicious hosts, `REQUIRES APPROVAL` actions, and **detection candidates**: queries that worked well, for your detection team to turn into rules.

### Hunting from another agent's report

A common real-world flow: [threat-intel-analyst](threat-intel-analyst.md) researches a campaign, then soc-analyst checks **your** logs for it. The same pattern works with a [vulnerability-exposure-analyst](vulnerability-exposure-analyst.md) report (`vuln:`) or an escalated soc-analyst triage report (`escalation:`).

**Step A: get the brief** (Claude Code chat, select **@threat-intel-analyst**):

```text
subject: Shai-Hulud npm worm scope: campaign
```

**Step B: save its JSON block to a file** (same chat):

```text
Save only the JSON block from the threat-intel-analyst report above to incidents/notes/intel-shai-hulud.json
```

**Step C: start the hunt with the brief *and* your environment** (select **@soc-analyst**):

```text
mode: hunt intel: incidents/notes/intel-shai-hulud.json siem: kql sources: incidents/notes/sources.md context: incidents/notes/context.md scope: developer laptops (150) window: last 30 days
```

Then continue as usual: run the queries in your SIEM and reply `results ready` with coverage notes.

> **Don't just say "hand the JSON to soc-analyst".** That passes the intel but not your environment, so you get vendor-neutral Sigma with generic field names (`ADJUST FIELD NAMES`), no scope count (so no coverage judgement), and no knowledge of what is normal for you. Always add `siem:`, `sources:`, `context:`, `scope:` and `window:`.

What soc-analyst takes from the brief:

| From the brief | Becomes |
|---|---|
| IPs and domains | Network queries: which hosts connected to them (EDR network, firewall, proxy, DNS logs) |
| File hashes | Process / file queries: where these files appeared or ran |
| Package names and versions | Which machines installed them |
| ATT&CK techniques and behaviours | Behaviour queries that still work after the attacker changes IPs and domains |
| Hunting ideas | Hypotheses with ABLE tables |

Things to know:
- It hunts **in your logs**: it never scans, pings or connects to anything, so it only sees what your logs contain (see coverage and visibility).
- **IOCs go stale quickly**; a clean IOC sweep alone is weak evidence, which is why behaviour queries are included.
- **One way only:** your internal hostnames and users are never sent back to the web, and soc-analyst does not re-research the campaign.

### Tips

- **Results file over 2,000 rows?** The agent won't read it all. It marks the query `TOO_LARGE` and gives you an aggregated version to run instead.
- **Missing a results file** is never treated as "no results".
- **Repeat or extend a hunt later:** add `previous: <the earlier hunt result's JSON>`.
- **Try it with test data:** the README's "Try it" has a ready-made hunt-analysis prompt using [`tests/soc-analyst/fixtures/hunt-01/`](../../tests/soc-analyst/fixtures/hunt-01/).

## In GitHub Copilot

Pick **soc-analyst** in the agent dropdown and send the Step 2 input (without "Use the … subagent."). Approve page-fetch calls for public lookups. For hunts, send the hunt input, then reply in the same chat with `results: …` after running the queries.

## Quick reference

| Input | Purpose |
|---|---|
| `alert:` | One alert, or several that may be one incident (required) |
| `context:` | Known-good ranges, allowlists, tickets, time zone |
| `category:` | Force a category |
| `depth: thorough` | More queries and lookups |
| `?` | Print the usage card |
| `mode: hunt` + `hypothesis:` / `intel:` / `vuln:` / `escalation:` / `baseline:` | Hunt mode starting point |
| `siem:` | Hunt query language: `kql`, `esql`, `spl`, `sigma` (main); `crowdstrike`, `sentinelone`, `cortex`, `chronicle`, `qradar`, `sumo`, `wazuh`, `carbonblack`, `datadog`, `sql: <engine>`, `osquery`, `vql`, `yara` (extended) |
| `sources:`, `context:`, `scope:`, `window:` | Your data sources note, context note, scope (with a count), time range |
| `results:` + `plan:` | Hunt analysis (Claude passes these for you in Claude Code) |
