#!/usr/bin/env python3
"""Excel helper for the vulnerability response agents.

Commands:
  tracker <saved message.md> [--out <file.xlsx>]
      Build the remediation tracker workbook from a saved vulnerability-remediation-engineer
      message (its record JSON): Summary, Findings, Owners, Follow-ups, Exceptions, EOL, KPIs, Log.
  convert <file.xlsx|.xlsm|.xls|.csv> [--out <file.converted.md>]
      Same as tools/tprm/tprm.py convert: values only, macros never run.

Needs: Python 3.9+ and openpyxl (python -m pip install openpyxl). Reads only the file you name.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tprm"))
import tprm  # noqa: E402  (shared Excel helpers: styles, write_table, convert)

AGENT = "vulnerability-remediation-engineer"

COLOURS = {
    "verified fixed": "green", "within sla": "green", "false positive": "grey", "exception": "grey",
    "paused": "grey", "fix claimed": "amber", "due soon": "amber", "not verified": "amber",
    "reassignment pending": "amber", "expiring": "amber", "incomplete": "amber", "claimed": "amber",
    "open": "amber", "overdue": "red", "reopened": "red", "closed by hand": "red", "expired": "red",
    "recommend reject": "red", "no plan": "red", "evidenced": "green", "active": "green",
}


def die(msg):
    print("ERROR: " + msg, file=sys.stderr)
    sys.exit(1)


def load(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    rec = None
    for b in re.findall(r"```json\s*\n(.*?)```", text, re.S):
        try:
            o = json.loads(b)
        except ValueError:
            continue
        if isinstance(o, dict) and o.get("agent") == AGENT:
            rec = o
    if not rec:
        die("no %s JSON block found in %s. Save the agent's whole message, from its first line to "
            "'Validation: NOT RUN (chat mode).'" % (AGENT, path))
    return rec


def colour(ws, col, S):
    for row in range(2, ws.max_row + 1):
        c = ws["%s%d" % (col, row)]
        v = str(c.value or "").strip().lower()
        for k, f in COLOURS.items():
            if v == k or v.startswith(k):
                c.fill = S[f]
                break


def col_of(header, name):
    from openpyxl.utils import get_column_letter
    return get_column_letter(header.index(name) + 1)


def tracker(src, out):
    rec = load(src)
    S, openpyxl = tprm.styles()
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Summary"
    f = rec.get("findings") or []
    count = {}
    for x in f:
        count[x.get("status") or "unknown"] = count.get(x.get("status") or "unknown", 0) + 1
    overdue = sum(1 for x in f if str(x.get("sla_state") or "").lower().startswith("overdue"))
    lines = [("Vulnerability remediation tracker", S["title"]),
             ("Mode: %s   As of: %s   Agent version: %s" % (rec.get("mode"), rec.get("as_of"), rec.get("version")), None),
             ("Policy: %s" % (rec.get("policy") or "none supplied"), None),
             ("Built: %s from %s" % (dt.date.today().isoformat(), os.path.basename(src)), None), ("", None),
             ("Findings: %d   Overdue: %d" % (len(f), overdue), S["bold"])]
    lines += [("  %s: %d" % (k, v), None) for k, v in sorted(count.items())]
    if rec.get("campaign", {}).get("cve"):
        c = rec["campaign"]
        lines += [("", None), ("Campaign %s: %s of %s verified fixed" % (c.get("cve"), c.get("verified_fixed"), c.get("in_scope")), S["bold"])]
    if rec.get("suspicious_input"):
        lines += [("", None), ("Suspicious input: %s" % "; ".join(map(str, rec["suspicious_input"])), None)]
    lines += [("", None), ("Only 'Verified fixed' counts as fixed. Decisions are recorded only from named people.", None)]
    for i, (t, font) in enumerate(lines, start=1):
        c = ws.cell(row=i, column=1, value=t)
        if font:
            c.font = font
    ws.column_dimensions["A"].width = 110

    def sheet(title, header, rows, widths, colour_cols=()):
        w = wb.create_sheet(title)
        tprm.write_table(w, header, rows, widths, S=S)
        for name in colour_cols:
            colour(w, col_of(header, name), S)
        return w

    h = ["ID", "Asset", "Finding", "Owner", "Decision", "Severity", "First seen", "Last seen", "Due date",
         "SLA state", "Status", "Status since", "Fix group", "Evidence"]
    sheet("Findings", h, [[x.get("id"), x.get("asset"), x.get("finding"), x.get("owner"), x.get("decision"),
                           x.get("severity"), x.get("first_seen"), x.get("last_seen"), x.get("due_date"),
                           x.get("sla_state"), x.get("status"), x.get("status_since"), x.get("fix_group"),
                           x.get("evidence") or []] for x in f],
          [8, 28, 18, 18, 10, 10, 12, 12, 12, 16, 18, 12, 10, 18], ("SLA state", "Status"))

    owners = {}
    for x in f:
        o = owners.setdefault(x.get("owner") or "unknown", {"open": 0, "overdue": 0, "fixed": 0, "exception": 0})
        st = str(x.get("status") or "").lower()
        if st == "verified fixed":
            o["fixed"] += 1
        elif st == "exception":
            o["exception"] += 1
        elif st != "false positive":
            o["open"] += 1
        if str(x.get("sla_state") or "").lower().startswith("overdue"):
            o["overdue"] += 1
    sheet("Owners", ["Owner", "Open (not verified fixed)", "Overdue", "Verified fixed", "Exceptions"],
          [[k, v["open"], v["overdue"], v["fixed"], v["exception"]] for k, v in sorted(owners.items())],
          [30, 22, 10, 14, 12])

    sheet("Follow-ups", ["Owner", "Stage", "To", "Cc", "Items"],
          [[x.get("owner"), x.get("stage"), x.get("to") or [], x.get("cc") or [], x.get("items") or []]
           for x in rec.get("followups") or []], [28, 18, 30, 30, 50])

    sheet("Exceptions", ["ID", "Owner", "Findings", "Requested until", "Approved until", "Approved by", "State",
                         "Recommendation", "Controls"],
          [[x.get("id"), x.get("owner"), x.get("findings") or [], x.get("requested_until"), x.get("approved_until"),
            x.get("approved_by"), x.get("state"), x.get("recommendation"),
            "; ".join("%s (%s)" % (c.get("control"), c.get("status")) for c in x.get("controls") or [])]
           for x in rec.get("exceptions") or []], [8, 20, 24, 14, 14, 24, 12, 28, 40], ("State", "Recommendation"))

    sheet("EOL", ["Asset", "Product", "End of support", "Plan", "Target date", "Finding"],
          [[x.get("asset"), x.get("product"), x.get("end_of_support"), x.get("plan") or "no plan", x.get("target_date"),
            x.get("finding")] for x in rec.get("eol") or []], [28, 24, 14, 14, 12, 40], ("Plan",))

    sheet("KPIs", ["KPI", "Value", "Formula", "N"],
          [[x.get("kpi"), x.get("value"), x.get("formula"), x.get("n")] for x in rec.get("kpis") or []],
          [40, 14, 60, 8])

    sheet("Log", ["When", "Who", "What", "Why", "Evidence"],
          [[x.get("when"), x.get("who"), x.get("what"), x.get("why"), x.get("evidence") or []]
           for x in rec.get("log") or []], [18, 26, 50, 40, 20])

    out = out or "remediation-tracker-%s.xlsx" % (rec.get("as_of") or dt.date.today().isoformat())
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    wb.save(out)
    print("Wrote %s (%d findings)" % (out, len(f)))


def main():
    p = argparse.ArgumentParser(description="Excel helper for the vulnerability response agents.")
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("tracker")
    t.add_argument("file")
    t.add_argument("--out")
    c = sub.add_parser("convert")
    c.add_argument("file")
    c.add_argument("--out")
    a = p.parse_args()
    if not os.path.exists(a.file):
        die("file not found: %s" % a.file)
    if a.cmd == "tracker":
        tracker(a.file, a.out)
    else:
        tprm.convert(a.file, a.out)


if __name__ == "__main__":
    main()
