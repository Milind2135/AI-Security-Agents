# Vulnerability response tools

`vr.py` builds Excel files from the vulnerability response agents' saved messages. It reads only the file you name, never runs macros, and needs Python 3.9+ with `openpyxl` (`python -m pip install openpyxl`). It reuses the helpers in `tools/tprm/tprm.py`.

| Command | What it does |
|---|---|
| `python tools/vuln-response/vr.py tracker <saved message.md>` | Remediation tracker from a vulnerability-remediation-engineer message: Summary, Findings (status and SLA colours), Owners, Follow-ups, Exceptions, EOL, KPIs, Log |
| `python tools/vuln-response/vr.py convert <file.xlsx/.xls/.csv>` | Excel or CSV to `.converted.md` (values only) so an agent can read it |

Save the **whole** agent message (from its first line to `Validation: NOT RUN (chat mode).`). Keep saved messages and workbooks in `docs/vuln-response/` (git-ignored).
