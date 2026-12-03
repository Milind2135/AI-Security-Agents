"""Passive outside-in checks of a vendor's email and web security (used by tprm.py outside-in).

What it does (and nothing more): public DNS lookups (MX, SPF, DMARC, MTA-STS, TLS-RPT, DS, CAA, CNAME/A),
a normal HTTPS visit to the domain's home page, one plain-HTTP visit to see the redirect, the MTA-STS policy
file and /.well-known/security.txt, and the TLS certificate the site presents. At most about 12 requests
per domain, one per second.

What it never does: port scans, vulnerability probes, logins, form posts, crawling, brute force,
breach lookups of people's email addresses, or any request to hosts other than the confirmed domain
and its standard mail-policy / www names.
"""
import datetime as dt
import json
import re
import socket
import ssl
import time
import urllib.error
import urllib.request

VERSION = "1.0"
UA = "tprm-outside-in/1.0 (passive vendor security check; contact via the requesting company)"
ORDER = {"Pass": 0, "Info": 0, "Not measured": 1, "Weak": 2, "Fail": 3}


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


class Live:
    mode = "live"

    def __init__(self, delay=1.0):
        self.delay = delay
        self.count = 0
        try:
            import dns.resolver  # noqa: F401
            self.dns_ok = True
        except ImportError:
            self.dns_ok = False

    def _pause(self):
        self.count += 1
        time.sleep(self.delay)

    def dns(self, name, rtype):
        if not self.dns_ok:
            return {"error": "dnspython not installed (python -m pip install dnspython)"}
        import dns.resolver
        self._pause()
        try:
            ans = dns.resolver.resolve(name, rtype, lifetime=8)
            out = []
            for r in ans:
                if rtype == "TXT":
                    out.append(b"".join(r.strings).decode("utf-8", "replace"))
                else:
                    out.append(r.to_text())
            return {"records": out}
        except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
            return {"records": []}
        except Exception as e:  # timeout, no nameservers
            return {"error": type(e).__name__}

    def get(self, url):
        self._pause()
        opener = urllib.request.build_opener(_NoRedirect)
        req = urllib.request.Request(url, headers={"User-Agent": UA}, method="GET")
        try:
            with opener.open(req, timeout=10) as r:
                body = r.read(20000).decode("utf-8", "replace")
                return {"status": r.status, "headers": {k.lower(): v for k, v in r.headers.items()}, "body": body}
        except urllib.error.HTTPError as e:
            return {"status": e.code, "headers": {k.lower(): v for k, v in e.headers.items()}, "body": ""}
        except Exception as e:
            return {"error": "%s: %s" % (type(e).__name__, str(e)[:120])}

    def tls(self, host):
        self._pause()
        ctx = ssl.create_default_context()
        try:
            with socket.create_connection((host, 443), timeout=10) as s:
                with ctx.wrap_socket(s, server_hostname=host) as t:
                    c = t.getpeercert()
                    return {"version": t.version(), "cipher": (t.cipher() or [None])[0],
                            "issuer": dict(x[0] for x in c.get("issuer", [])),
                            "subject": dict(x[0] for x in c.get("subject", [])),
                            "not_after": c.get("notAfter"), "verified": True}
        except ssl.SSLCertVerificationError as e:
            return {"verified": False, "error": "certificate verification failed: %s" % str(e)[:120]}
        except Exception as e:
            return {"error": "%s: %s" % (type(e).__name__, str(e)[:120])}


class Replay:
    """Answers from a recorded JSON file, for tests and demonstrations (no network)."""
    mode = "replay"

    def __init__(self, path):
        with open(path, encoding="utf-8") as f:
            self.data = json.load(f)
        self.count = 0

    def dns(self, name, rtype):
        self.count += 1
        return self.data.get("dns", {}).get("%s %s" % (rtype, name), {"records": []})

    def get(self, url):
        self.count += 1
        return self.data.get("http", {}).get(url, {"error": "no recorded answer"})

    def tls(self, host):
        self.count += 1
        return self.data.get("tls", {}).get(host, {"error": "no recorded answer"})


def _days_left(not_after, now):
    try:
        exp = dt.datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z")
        return (exp - now).days, exp.date().isoformat()
    except (TypeError, ValueError):
        return None, None


def check(domain, probe, now=None):
    now = now or dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
    res = []

    def add(cid, name, result, value, detail, questions):
        res.append({"id": cid, "check": name, "result": result, "value": value, "detail": detail, "questions": questions})

    mx = probe.dns(domain, "MX")
    has_mx = bool(mx.get("records"))
    add("E1", "Mail servers (MX)", "Info" if "error" not in mx else "Not measured",
        "; ".join(mx.get("records", [])) or mx.get("error") or "none", "Domain receives email" if has_mx else
        "No MX: the domain does not receive email", [])

    txt = probe.dns(domain, "TXT")
    spf = [r for r in txt.get("records", []) if r.lower().startswith("v=spf1")]
    if "error" in txt:
        add("E2", "SPF", "Not measured", txt["error"], "", ["NET-02.1"])
    elif not spf:
        add("E2", "SPF", "Fail", "none", "No SPF record: anyone can claim to send mail from this domain", ["NET-02.1"])
    elif len(spf) > 1:
        add("E2", "SPF", "Fail", " | ".join(spf), "More than one SPF record makes SPF invalid", ["NET-02.1"])
    else:
        r = spf[0].lower()
        if "+all" in r:
            add("E2", "SPF", "Fail", spf[0], "+all allows any sender", ["NET-02.1"])
        elif "?all" in r or not re.search(r"[~-]all", r):
            add("E2", "SPF", "Weak", spf[0], "Neutral or missing 'all' policy", ["NET-02.1"])
        else:
            add("E2", "SPF", "Pass", spf[0], "-all (hard fail)" if "-all" in r else "~all (soft fail)", ["NET-02.1"])

    d = probe.dns("_dmarc." + domain, "TXT")
    dm = [r for r in d.get("records", []) if r.lower().startswith("v=dmarc1")]
    if "error" in d:
        add("E3", "DMARC", "Not measured", d["error"], "", ["NET-02"])
    elif not dm:
        add("E3", "DMARC", "Fail", "none", "No DMARC policy: spoofed email from this domain is not blocked", ["NET-02"])
    else:
        tags = dict(t.strip().split("=", 1) for t in dm[0].split(";") if "=" in t)
        p = tags.get("p", "").strip().lower()
        pct = tags.get("pct", "100").strip()
        if p in ("reject", "quarantine") and pct == "100":
            add("E3", "DMARC", "Pass", dm[0], "Enforced (p=%s)" % p, ["NET-02"])
        else:
            add("E3", "DMARC", "Weak", dm[0], "Monitoring only (p=%s, pct=%s): spoofed mail still delivered" % (p or "?", pct), ["NET-02"])

    s = probe.dns("_mta-sts." + domain, "TXT")
    sts = [r for r in s.get("records", []) if r.lower().startswith("v=stsv1")]
    if not has_mx:
        add("E4", "MTA-STS", "Info", "n/a", "No MX — not relevant", ["NET-02.2"])
    elif not sts:
        add("E4", "MTA-STS", "Weak", "none", "Inbound mail encryption is not enforced", ["NET-02.2"])
    else:
        pol = probe.get("https://mta-sts.%s/.well-known/mta-sts.txt" % domain)
        m = re.search(r"mode:\s*(\w+)", pol.get("body", "") or "")
        mode = m.group(1).lower() if m else None
        add("E4", "MTA-STS", "Pass" if mode == "enforce" else "Weak", "mode=%s" % (mode or "policy file not readable"),
            "Enforced" if mode == "enforce" else "Testing mode or policy file missing", ["NET-02.2"])

    t = probe.dns("_smtp._tls." + domain, "TXT")
    rpt = [r for r in t.get("records", []) if r.lower().startswith("v=tlsrptv1")]
    add("E5", "TLS-RPT", "Info" if not has_mx else ("Pass" if rpt else "Weak"), rpt[0] if rpt else "none",
        "Mail TLS failure reporting " + ("configured" if rpt else "not configured"), ["NET-02.2"])

    ds = probe.dns(domain, "DS")
    add("E6", "DNSSEC", "Not measured" if "error" in ds else ("Pass" if ds.get("records") else "Weak"),
        "DS record present" if ds.get("records") else ds.get("error", "no DS record"),
        "Signed zone" if ds.get("records") else "DNS answers are not signed", ["NET-02.3"])

    caa = probe.dns(domain, "CAA")
    add("E7", "CAA", "Not measured" if "error" in caa else ("Pass" if caa.get("records") else "Weak"),
        "; ".join(caa.get("records", [])) or caa.get("error", "none"),
        "Limits which CAs may issue certificates" if caa.get("records") else "Any CA may issue certificates", ["NET-02.3"])

    https = probe.get("https://%s/" % domain)
    hdr = https.get("headers", {}) if "error" not in https else {}
    if "error" in https:
        add("W1", "HTTPS reachable", "Fail", https["error"], "Home page not reachable over HTTPS", ["NET-03"])
    else:
        add("W1", "HTTPS reachable", "Pass" if https.get("status", 500) < 400 else "Weak", "HTTP %s" % https.get("status"),
            "", ["NET-03"])
        if https.get("status") in (301, 302, 307, 308):
            loc = hdr.get("location", "")
            add("W1b", "Home page redirect target", "Info", loc, "Headers below are from the first response", [])

    http = probe.get("http://%s/" % domain)
    loc = (http.get("headers") or {}).get("location", "")
    if "error" in http:
        add("W2", "HTTP to HTTPS redirect", "Not measured", http["error"], "", ["NET-03"])
    else:
        add("W2", "HTTP to HTTPS redirect", "Pass" if loc.lower().startswith("https://") else "Fail",
            "HTTP %s -> %s" % (http.get("status"), loc or "no redirect"), "", ["NET-03"])

    tl = probe.tls(domain)
    if "error" in tl and tl.get("verified") is not False:
        add("W3", "TLS version and certificate", "Not measured", tl["error"],
            "Direct connection not possible from this network (e.g. a proxy); headers still checked", ["NET-03.1"])
    elif tl.get("verified") is False:
        add("W3", "TLS version and certificate", "Fail", tl.get("error"), "Certificate not trusted or wrong name", ["NET-03.1"])
    else:
        days, exp = _days_left(tl.get("not_after"), now)
        ver = tl.get("version") or ""
        result = "Pass"
        notes = []
        if ver not in ("TLSv1.2", "TLSv1.3"):
            result, _ = "Fail", notes.append("old protocol %s" % ver)
        if days is not None and days < 0:
            result = "Fail"; notes.append("certificate expired")
        elif days is not None and days < 30:
            result = "Weak" if result == "Pass" else result; notes.append("certificate expires in %d days" % days)
        add("W3", "TLS version and certificate", result,
            "%s; issuer %s; expires %s" % (ver, tl.get("issuer", {}).get("organizationName") or tl.get("issuer", {}).get("commonName"), exp),
            "; ".join(notes) or "Modern TLS, valid certificate", ["NET-03.1"])

    hsts = hdr.get("strict-transport-security", "")
    m = re.search(r"max-age=(\d+)", hsts)
    age = int(m.group(1)) if m else 0
    add("W4", "HSTS", "Not measured" if not hdr else ("Pass" if age >= 15552000 else ("Weak" if age else "Fail")),
        hsts or "missing", "At least 180 days required for Pass", ["NET-03"])

    csp = hdr.get("content-security-policy", "")
    present = {"Content-Security-Policy": bool(csp),
               "X-Frame-Options or frame-ancestors": bool(hdr.get("x-frame-options")) or "frame-ancestors" in csp,
               "X-Content-Type-Options: nosniff": hdr.get("x-content-type-options", "").lower() == "nosniff",
               "Referrer-Policy": bool(hdr.get("referrer-policy"))}
    n = sum(present.values())
    add("W5", "Security headers", "Not measured" if not hdr else ("Pass" if n == 4 else ("Weak" if n else "Fail")),
        ", ".join("%s %s" % (k, "yes" if v else "no") for k, v in present.items()), "", ["NET-03.2"])

    banner = " ".join(x for x in (hdr.get("server", ""), hdr.get("x-powered-by", "")) if x)
    add("W6", "Software version shown", "Not measured" if not hdr else ("Weak" if re.search(r"\d", banner) else "Pass"),
        banner or "not shown", "Version numbers help attackers pick exploits" if re.search(r"\d", banner) else "", ["NET-03.3"])

    st = probe.get("https://%s/.well-known/security.txt" % domain)
    body = st.get("body", "") or ""
    if st.get("status") == 200 and re.search(r"(?im)^contact:", body):
        m = re.search(r"(?im)^expires:\s*(\S+)", body)
        expired = False
        if m:
            try:
                expired = dt.datetime.fromisoformat(m.group(1).replace("Z", "+00:00")).replace(tzinfo=None) < now
            except ValueError:
                pass
        add("W7", "security.txt", "Weak" if expired else "Pass", "present" + ("; expired" if expired else ""),
            "Vulnerability disclosure contact published", ["TVM-02"])
    else:
        add("W7", "security.txt", "Not measured" if "error" in st else "Weak", "missing",
            "No published way to report vulnerabilities", ["TVM-02"])

    www = probe.dns("www." + domain, "CNAME")
    a = probe.dns(domain, "A")
    attribution = {"www_cname": www.get("records", []), "a_records": a.get("records", []),
                   "cert_subject_org": (tl.get("subject") or {}).get("organizationName"),
                   "cert_subject_cn": (tl.get("subject") or {}).get("commonName"),
                   "note": "Compare with the vendor's legal entity; a CNAME to a hosting or marketing platform means "
                           "the website may be run by a third party."}
    return res, attribution, getattr(probe, "count", None)


def compare(old, new):
    oldm = {c["id"]: c for c in old.get("checks", [])}
    worse = []
    for c in new.get("checks", []):
        o = oldm.get(c["id"])
        if o and ORDER.get(c["result"], 0) > ORDER.get(o["result"], 0):
            worse.append({"id": c["id"], "check": c["check"], "was": o["result"], "now": c["result"], "value": c["value"]})
    for c in new.get("checks", []):
        if c["id"] == "W3" and re.search(r"expires in (\d+) days", c.get("detail", "")):
            worse.append({"id": "W3", "check": "Certificate expiry", "was": "", "now": c["detail"], "value": c["value"]})
    return worse


def render(domain, probe, results, attribution, count, when, previous=None):
    rec = {"tool": "tprm-outside-in", "version": VERSION, "domain": domain, "checked_at": when, "mode": probe.mode,
           "requests": count, "checks": results, "attribution": attribution}
    if previous is not None:
        rec["compare"] = {"previous_checked_at": previous.get("checked_at"), "worse": compare(previous, rec)}
    lines = ["# Outside-in check: %s" % domain, "",
             "Checked %s (UTC) by tools/tprm/tprm.py outside-in v%s, mode **%s**, %s requests." % (when, VERSION, probe.mode, count),
             "",
             "Evidence status for these results: **Observed externally (%s)** — point-in-time; shows only what is "
             "visible from the internet, never internal controls." % when[:10], "",
             "Not done (by design): port scans, vulnerability tests, logins, crawling, breach lookups of people's emails.", "",
             "| ID | Check | Result | Value | Detail | Questions |", "|---|---|---|---|---|---|"]
    for r in results:
        lines.append("| %s | %s | %s | %s | %s | %s |" % (r["id"], r["check"], r["result"],
                                                         str(r["value"]).replace("|", "\\|"), r["detail"], ", ".join(r["questions"])))
    lines += ["", "## Attribution (who runs this domain?)",
              "- www CNAME: %s" % (", ".join(attribution["www_cname"]) or "none"),
              "- A records: %s" % (", ".join(attribution["a_records"]) or "none"),
              "- Certificate organisation: %s (CN %s)" % (attribution["cert_subject_org"] or "not stated", attribution["cert_subject_cn"]),
              "- %s" % attribution["note"]]
    if previous is not None:
        lines += ["", "## Compared with %s" % previous.get("checked_at")]
        w = rec["compare"]["worse"]
        lines += ["- %s %s: %s → %s (%s)" % (x["id"], x["check"], x["was"] or "-", x["now"], x["value"]) for x in w] or ["- Nothing got worse."]
    lines += ["", "```json", json.dumps(rec, indent=1), "```", ""]
    return "\n".join(lines), rec
