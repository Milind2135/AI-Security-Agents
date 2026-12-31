# Vulnerability response policy (company template)

Copy this file to `docs/vuln-response/_policy/policy.md` (private, never pushed to GitHub) and fill in every `<…>`. The vulnerability agents read it every time:
- **vulnerability-exposure-analyst** uses sections 3–4 for due dates;
- **vulnerability-remediation-engineer** uses sections 3–8;
- **vulnerability-response-manager** uses all of it.

**The agents never invent a value.** A section left empty means "not defined": the agents say so and leave the item without a deadline or rule. Write values exactly as your approved policy states them, and give its name, version and approval date below.

| Field | Value |
|---|---|
| Policy name, version | `<e.g. Vulnerability Management Standard v3.2>` |
| Approved by, date | `<name, role>, <YYYY-MM-DD>` |
| Next review | `<YYYY-MM-DD>` |

## 1. Roles
| Role | Who (role or team, not personal data) | Can approve |
|---|---|---|
| Vulnerability response manager | `<role>` | `<e.g. Standard exceptions up to 30 days>` |
| Asset / system owner | from the CMDB `owner` field | `<nothing / fix plan>` |
| Team leads (infrastructure, cloud, application, end-user technology, OT) | `<roles>` | `<…>` |
| Exception approver (level 1) | `<role>` | `<e.g. up to 90 days, not for actively exploited>` |
| Exception approver (level 2) | `<role, e.g. CISO>` | `<e.g. anything else>` |
| Risk acceptance | `<role, e.g. business risk owner>` | `<…>` |

## 2. Emergency criteria
A case is **Emergency** if any of these is true (delete or change rows to match your policy):
| # | Criterion |
|---|---|
| E1 | `<e.g. Listed in CISA KEV or vendor/government confirms active exploitation, and at least one affected asset is internet-facing>` |
| E2 | `<e.g. Critical severity and affects an essential (crown-jewel) system>` |
| E3 | `<e.g. An advisory from a regulator or national CERT that names our sector or a product we use>` |
| E4 | `<e.g. Signs of compromise linked to the vulnerability>` |

Emergency update rhythm: `<e.g. status to CISO every 4 hours until contained, then daily>`.
Emergency decision forum: `<e.g. vulnerability response call chaired by the vulnerability response manager>`.

## 3. Remediation SLAs (calendar days from clock start)
By decision from **vulnerability-exposure-analyst**:
| Decision | Internet-facing | Internal | Notes |
|---|---|---|---|
| Act | `<days>` | `<days>` | |
| Attend | `<days>` | `<days>` | |
| Track* | `<days>` | `<days>` | |
| Track | `<days>` | `<days>` | |
| Investigate first / Investigate (coverage unknown) | `<days to establish status>` | `<days>` | |

By scanner severity (for findings that have no exposure-analyst decision):
| Scanner severity | Days | Notes |
|---|---|---|
| Critical | `<days>` | |
| High | `<days>` | |
| Medium | `<days>` | |
| Low | `<days>` | |

Regulatory or contractual deadlines that are shorter than the table (they win):
| Requirement | Deadline | Applies to | Source (document, section) |
|---|---|---|---|
| `<…>` | `<…>` | `<…>` | `<…>` |

## 4. Clock start and stop
- Clock starts: `<e.g. date the scanner first detected the finding (first seen)>`.
- Clock stops: `<e.g. verified closure (section 5) or an approved exception (stops until the exception expires)>`.
- Clock pauses: `<e.g. none / vendor has no fix — pause until fix released, max N days>`.

## 5. Proof of fix (closure)
- Accepted evidence: `<e.g. a later authenticated scan by the scanner that found it, covering that asset, no longer reports the finding; or version evidence from the inventory tool>`.
- Not accepted on its own: `<e.g. owner statement, change ticket closed, patch deployment report>`.
- Rescan within: `<e.g. 7 days of the owner's fix claim>`.
- A finding seen again after closure is **reopened** with the original first-seen date: `<yes / no>`.

## 6. Exceptions (risk acceptance)
- Required fields: owner, asset(s), finding(s), reason, compensating controls (with evidence), risk rating, requested end date, approver, review date.
- Maximum duration: `<e.g. 90 days Standard; 30 days for actively exploited; never for E1>`.
- Renewals: `<e.g. at most 2, each needs a new approval>`.
- On expiry: `<e.g. the finding reopens and its SLA restarts at 0 days>`.
- Not allowed: `<e.g. internet-facing actively exploited without isolation>`.

## 7. Escalation ladder
| When | Who is told | By |
|---|---|---|
| `<e.g. 7 days before due>` | owner | reminder |
| `<e.g. due date passed>` | owner + owner's manager | overdue notice |
| `<e.g. 14 days overdue>` | team lead + vulnerability response manager | escalation |
| `<e.g. 30 days overdue, or any Emergency item overdue>` | `<CISO / risk committee>` | executive escalation |

## 8. End-of-life (unsupported) systems
- A plan is required within `<days>` of a system becoming unsupported.
- Accepted plans: upgrade, replace, decommission, isolate (isolation needs evidence: network segment, access list, monitoring).
- Unsupported systems with no plan are reported to `<role>` every `<period>`.

## 9. Reporting
- Weekly status to: `<roles>`; monthly management report to: `<roles>`.
- KPIs reported: `<e.g. % verified fixed within SLA, median days to verified fix, overdue by team, exceptions active / expiring / expired without review>`.
- Control references for audits (your own mapping, e.g. ISO/IEC 27001:2022 Annex A, NIST CSF 2.0, PCI DSS v4.0.1, local regulation): `<control IDs and sources>`.
