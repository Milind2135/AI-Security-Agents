# Evidence request guide (what auditors accept)

The audit plan lists the exact evidence for each test step (from `audit-programme.csv`). In general:

| Strength | Examples | Counts as |
|---|---|---|
| **Operating evidence** (best) | Configuration or tenant-settings exports, logs, monitoring exports, approval records, minutes, test results with full records, access-review records, deletion records | `Verified` if it covers the audit period |
| **Design evidence** | Policies, procedures, architecture, model cards | `Documented` — shows intent, not that the control works |
| **Statements** | Emails, interview notes, questionnaire answers, vendor marketing | `Claimed` |

Test results (adversarial, bias, VAPT, explainability) are accepted only if they show: tester, date, model version (and hash), dataset or prompt version, tool and version, test cases or payloads, expected and actual result.

Export spreadsheets as `.xlsx` or `.csv`; Claude converts them with `python tools/tprm/tprm.py convert <file>` before the auditor reads them. Remove secrets and real personal data before sharing.
