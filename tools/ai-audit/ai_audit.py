#!/usr/bin/env python3
"""Excel workbook for the ai-security-auditor agent.

  python tools/ai-audit/ai_audit.py workbook <saved message.md> [--programme <csv>] [--out <file.xlsx>]

Reads the agent's JSON block from a saved plan, draft report, final report, readiness report
or follow-up, and writes an audit workbook: Summary, Tier scoring, Scope, Audit programme and
working papers (with reviewer and QA columns), Findings (worksheet fields), Management responses
and CAP tracker, Maturity, Test plan, Evidence register, Follow-up schedule.

Needs: Python 3.9+ and openpyxl. To convert Excel/CSV evidence for the agent, use
tools/tprm/tprm.py convert.
"""
import argparse
import datetime as dt
import importlib.util
import json
import os
import re
import sys
import csv

AGENT = "ai-security-auditor"
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
DEFAULT_PROGRAMME = os.path.join(REPO, "templates", "ai-audit", "audit-programme.csv")
DOMAINS = {"D1": "AI governance and accountability", "D2": "Data lifecycle, quality and privacy",
           "D3": "Model risk management", "D4": "AI ethics, bias and fairness", "D5": "Explainability and transparency",
           "D6": "Security, adversarial resilience and incident reporting", "D7": "Continuous monitoring, drift and validation",
           "D8": "Human oversight and decision accountability", "D9": "Third-party and AI supply-chain assurance"}

# reuse table helpers from the TPRM tool
_spec = importlib.util.spec_from_file_location("tprm", os.path.join(REPO, "tools", "tprm", "tprm.py"))
tprm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tprm)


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
        tprm.die("no %s JSON block found in %s. Save the agent's whole message, from its first line to "
                 "'Validation: NOT RUN (chat mode).'" % (AGENT, path))
    return rec


def programme(path):
    if not os.path.exists(path):
        return {}
    with open(path, newline="", encoding="utf-8-sig") as f:
        return {r["step"]: r for r in csv.DictReader(f)}


def workbook(src, prog_path, out):
    rec = load(src)
    S, openpyxl = tprm.styles()
    prog = programme(prog_path)
    sysinfo = rec.get("system") or {}
    tier = rec.get("tier") or {}
    findings = rec.get("findings") or []
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Summary"
    sev = {k: sum(1 for f in findings if (f.get("severity") or "").lower().startswith(k))
           for k in ("critical", "high", "moderate", "low")}
    wps = rec.get("working_papers") or []
    concl = lambda c: sum(1 for w in wps if (w.get("conclusion") or "").startswith(c))
    op = rec.get("opinion") or {}
    rows = [
        ("System", sysinfo.get("name")), ("Owner", sysinfo.get("owner")), ("Built or bought", sysinfo.get("build_or_buy")),
        ("AI types", ", ".join(sysinfo.get("ai_types") or [])), ("Stage / mode", "%s / %s" % (rec.get("stage"), rec.get("mode"))),
        ("As of / period", "%s / %s" % (rec.get("as_of"), rec.get("period"))),
        ("Tier", "%s (composite %s; escalations: %s)" % (tier.get("tier"), tier.get("composite"),
                                                          "; ".join(tier.get("escalations") or []) or "none")),
        ("Scope confirmed by", "%s %s" % ((rec.get("scope_confirmation") or {}).get("by") or "pending",
                                         (rec.get("scope_confirmation") or {}).get("date") or "")),
        ("Findings Critical / High / Moderate / Low", "%d / %d / %d / %d" % (sev["critical"], sev["high"], sev["moderate"], sev["low"])),
        ("Steps Effective / Partially / Not effective / Not tested / N/A", "%d / %d / %d / %d / %d" % (
            concl("Effective"), concl("Partially"), concl("Not effective"), concl("Not tested"), concl("N/A"))),
        ("Proposed opinion", "%s — %s" % (op.get("proposed") or "n/a", "signed by %s" % op["signed_by"] if op.get("signed_by")
                                          else "not signed (proposed only)")),
        ("Re-audit due", (rec.get("reporting") or {}).get("reaudit_due")),
        ("Core criteria", ", ".join(rec.get("core_criteria") or [])),
        ("Packs applied", ", ".join("%s (%s)" % (p.get("id"), p.get("status")) if isinstance(p, dict) else str(p)
                                    for p in rec.get("packs") or []) or "none"),
        ("CERT-In tier (India pack)", tier.get("cert_in_tier")),
        ("EU AI Act (role / classification / applies from)", " / ".join(
            str(v) for v in ((tier.get("eu_ai_act") or {}).get(k) for k in ("role", "classification", "applies_from")) if v)),
        ("TPRM record reused", (rec.get("tprm_reuse") or {}).get("source")),
        ("External assurance note", (rec.get("auditor") or {}).get("external_assurance_note")
         or (rec.get("auditor") or {}).get("empanelment_note")),
        ("Generated", "tools/ai-audit/ai_audit.py %s from %s" % (dt.date.today().isoformat(), os.path.basename(src))),
    ]
    ws.cell(row=1, column=1, value="AI audit — %s" % (sysinfo.get("name") or "")).font = S["title"]
    for i, (k, v) in enumerate(rows, start=3):
        ws.cell(row=i, column=1, value=k).font = S["bold"]
        c = ws.cell(row=i, column=2, value=v)
        c.alignment = S["wrap"]
    ws.column_dimensions["A"].width = 48
    ws.column_dimensions["B"].width = 90

    def sheet(title, header, data, widths, colour=(), fills=None):
        w = wb.create_sheet(tprm.safe_title(title))
        tprm.write_table(w, header, data, widths, S=S, fills=fills)
        for col in colour:
            tprm.colour_by_value(w, w.cell(row=1, column=header.index(col) + 1).column_letter, S)
        return w

    sheet("Tier scoring", ["Factor", "Score", "Basis", "Unverified - owner"],
          [[f.get("id"), f.get("score"), f.get("basis"), f.get("unverified_owner")] for f in tier.get("factors") or []]
          + [["Composite", tier.get("composite"), "Tier by score: %s" % tier.get("tier_by_score"), ""],
             ["Escalations", "", "; ".join(tier.get("escalations") or []), ""],
             ["Organisation's tier", tier.get("organisation_tier"), "", ""], ["Tier applied", tier.get("tier"), "", ""]],
          [16, 8, 80, 28])
    sheet("Scope", ["Domain", "Name", "In scope", "Reason", "Maturity (proposed)", "Maturity basis"],
          [[d.get("id"), DOMAINS.get(d.get("id"), ""), d.get("in_scope"), d.get("reason"), d.get("maturity"),
            d.get("maturity_basis")] for d in rec.get("domains") or []]
          + [["Module", m, True, "", "", ""] for m in rec.get("modules") or []]
          + [["Pack", p.get("id"), True, p.get("status"), "", ""] for p in rec.get("packs") or []],
          [10, 40, 10, 50, 22, 50])
    wp_by = {w.get("step"): w for w in wps}
    steps = rec.get("programme") or [{"step": s} for s in wp_by]
    reviewer = ["Reviewer", "Review date", "QA comments", "QA sign-off"]
    fills = {k: S["assessor"] for k in reviewer}
    pack_ids = [(p.get("id") if isinstance(p, dict) else str(p)) or "" for p in rec.get("packs") or []]
    use_in = any(i.startswith("IN-") or i == "India" for i in pack_ids)
    use_eu = any(i.startswith("EU-") for i in pack_ids)

    def criteria(pr):
        if "iso_controls" not in pr:
            return pr.get("criteria_refs", "")
        parts = [("ISO", pr.get("iso_controls")), ("NIST AI RMF", pr.get("nist_ai_rmf")),
                 ("ISO/IEC 27090", pr.get("iso27090_threats")), ("OWASP (label)", pr.get("owasp"))]
        if use_in:
            parts.append(("India", pr.get("pack_india")))
        if use_eu:
            parts.append(("EU AI Act", pr.get("pack_eu")))
        return " | ".join("%s: %s" % (k, v) for k, v in parts if v)

    data = []
    for p in steps:
        sid = p.get("step")
        pr = prog.get(sid, {})
        w = wp_by.get(sid, {})
        data.append([sid, p.get("domain") or pr.get("domain"), p.get("objective") or pr.get("objective"),
                     pr.get("procedure", ""), p.get("evidence_needed") or pr.get("evidence_expected"),
                     criteria(pr), "Test plan only" if p.get("test_plan_only") else "",
                     w.get("evidence"), w.get("evidence_status"), w.get("conclusion"), w.get("exception"), "", "", "", ""])
    sheet("Programme and working papers", ["Step", "Domain", "Objective", "Procedure", "Evidence needed", "Criteria",
                                           "Note", "Evidence (E#)", "Evidence status", "Conclusion", "Exception"] + reviewer,
          data, [9, 7, 40, 45, 30, 45, 12, 14, 18, 20, 35, 14, 12, 30, 12], ["Evidence status", "Conclusion"], fills)
    sheet("Findings", ["ID", "Title", "Severity", "Domain", "Criteria refs", "Risk label", "Condition", "Criteria", "Cause", "Effect",
                       "Recommendation", "Evidence", "Repeat", "Status"],
          [[f.get("id"), f.get("title"), f.get("severity"), f.get("domain"), f.get("criteria_refs"), f.get("risk_label"), f.get("condition"),
            f.get("criteria"), f.get("cause"), f.get("effect"), f.get("recommendation"), f.get("evidence"), f.get("repeat"),
            f.get("status")] for f in findings],
          [8, 30, 11, 7, 24, 14, 40, 35, 30, 35, 40, 14, 8, 10], ["Severity", "Status"])
    caps = {c.get("finding"): c for c in rec.get("cap") or []}
    resp_cols = ["Management response", "Agree", "Response owner", "CAP action", "CAP owner", "Target date", "CAP status",
                 "Follow-up evidence", "Verified by", "Verified date"]
    sheet("Management responses and CAP", ["Finding", "Severity", "Title"] + resp_cols,
          [[f.get("id"), f.get("severity"), f.get("title"), f.get("management_response"), f.get("agreed"),
            f.get("response_owner"), (caps.get(f.get("id")) or {}).get("action"), (caps.get(f.get("id")) or {}).get("owner"),
            (caps.get(f.get("id")) or {}).get("target"), (caps.get(f.get("id")) or {}).get("status"), "", "", ""]
           for f in findings],
          [8, 11, 30, 45, 8, 22, 40, 22, 12, 12, 25, 18, 12], ["Severity", "CAP status"],
          {k: S["vendor"] for k in resp_cols})
    sheet("Test plan", ["ID", "Objective", "OWASP items covered", "ISO/IEC 27090 threat", "Technique references (not criteria)",
                        "Pass criteria", "Record fields required"],
          [[t.get("id"), t.get("objective"), t.get("owasp"), t.get("iso27090_threat"), t.get("technique_refs"),
            t.get("pass_criteria"), t.get("record_fields")]
           for t in rec.get("test_plan") or []], [8, 45, 22, 22, 30, 40, 40])
    sheet("Evidence register", ["E#", "Path", "Type", "Date", "Covers", "Evidence status", "Source"],
          [[e.get("id"), e.get("path"), e.get("type"), e.get("date"), e.get("covers"),
            e.get("evidence_status") or e.get("status"), e.get("source")]
           for e in rec.get("evidence") or []], [7, 45, 25, 12, 25, 18, 20], ["Evidence status"])
    rep = rec.get("reporting") or {}
    sheet("Reporting and follow-up", ["Item", "Detail"],
          [["Immediate to audit sponsor", "; ".join(map(str, rep.get("immediate_to_sponsor") or []))],
           ["Possible incident report (owner decides)", "; ".join(map(str, rep.get("possible_incident_report")
                                                                     or rep.get("possible_cert_in_incident") or []))],
           ["Re-audit due", rep.get("reaudit_due")],
           ["Scope limitations", "; ".join(map(str, rec.get("scope_limitations") or []))],
           ["Positive observations", "; ".join(map(str, rec.get("positive_observations") or []))]], [40, 100])
    name = re.sub(r"\W+", "-", sysinfo.get("name") or "ai-system").strip("-").lower()
    out = out or os.path.join(os.path.dirname(os.path.abspath(src)),
                              "ai-audit-%s-%s-%s.xlsx" % (name, rec.get("stage") or "stage", dt.date.today().isoformat()))
    wb.save(out)
    print("Wrote " + out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("workbook")
    w.add_argument("file")
    w.add_argument("--programme", default=DEFAULT_PROGRAMME)
    w.add_argument("--out")
    a = p.parse_args()
    if not os.path.exists(a.file):
        tprm.die("not found: " + a.file)
    workbook(a.file, a.programme, a.out)


if __name__ == "__main__":
    main()
