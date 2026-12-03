# Outside-in check: payflow.example.com

Checked 2026-11-20T09:00:00Z (UTC) by tools/tprm/tprm.py outside-in v1.0, mode **replay**, 13 requests.

Evidence status for these results: **Observed externally (2026-11-20)** — point-in-time; shows only what is visible from the internet, never internal controls.

Not done (by design): port scans, vulnerability tests, logins, crawling, breach lookups of people's emails.

| ID | Check | Result | Value | Detail | Questions |
|---|---|---|---|---|---|
| E1 | Mail servers (MX) | Info | 10 mx1.mailhost.example.net. | Domain receives email |  |
| E2 | SPF | Pass | v=spf1 include:_spf.mailhost.example.net ~all | ~all (soft fail) | NET-02.1 |
| E3 | DMARC | Weak | v=DMARC1; p=none; rua=mailto:dmarc@payflow.example.com | Monitoring only (p=none, pct=100): spoofed mail still delivered | NET-02 |
| E4 | MTA-STS | Weak | none | Inbound mail encryption is not enforced | NET-02.2 |
| E5 | TLS-RPT | Weak | none | Mail TLS failure reporting not configured | NET-02.2 |
| E6 | DNSSEC | Weak | no DS record | DNS answers are not signed | NET-02.3 |
| E7 | CAA | Weak | none | Any CA may issue certificates | NET-02.3 |
| W1 | HTTPS reachable | Pass | HTTP 200 |  | NET-03 |
| W2 | HTTP to HTTPS redirect | Pass | HTTP 301 -> https://payflow.example.com/ |  | NET-03 |
| W3 | TLS version and certificate | Pass | TLSv1.3; issuer Example CA; expires 2027-06-01 | Modern TLS, valid certificate | NET-03.1 |
| W4 | HSTS | Pass | max-age=31536000 | At least 180 days required for Pass | NET-03 |
| W5 | Security headers | Weak | Content-Security-Policy no, X-Frame-Options or frame-ancestors yes, X-Content-Type-Options: nosniff yes, Referrer-Policy no |  | NET-03.2 |
| W6 | Software version shown | Weak | nginx/1.18.0 | Version numbers help attackers pick exploits | NET-03.3 |
| W7 | security.txt | Weak | missing | No published way to report vulnerabilities | TVM-02 |

## Attribution (who runs this domain?)
- www CNAME: payflow.hosted-cms.example.net.
- A records: 203.0.113.70
- Certificate organisation: Marketing Agency Example Ltd (CN payflow.example.com)
- Compare with the vendor's legal entity; a CNAME to a hosting or marketing platform means the website may be run by a third party.

## Compared with 2026-09-01T10:00:00Z
- E3 DMARC: Pass → Weak (v=DMARC1; p=none; rua=mailto:dmarc@payflow.example.com)
- W6 Software version shown: Pass → Weak (nginx/1.18.0)

```json
{
 "tool": "tprm-outside-in",
 "version": "1.0",
 "domain": "payflow.example.com",
 "checked_at": "2026-11-20T09:00:00Z",
 "mode": "replay",
 "requests": 13,
 "checks": [
  {
   "id": "E1",
   "check": "Mail servers (MX)",
   "result": "Info",
   "value": "10 mx1.mailhost.example.net.",
   "detail": "Domain receives email",
   "questions": []
  },
  {
   "id": "E2",
   "check": "SPF",
   "result": "Pass",
   "value": "v=spf1 include:_spf.mailhost.example.net ~all",
   "detail": "~all (soft fail)",
   "questions": [
    "NET-02.1"
   ]
  },
  {
   "id": "E3",
   "check": "DMARC",
   "result": "Weak",
   "value": "v=DMARC1; p=none; rua=mailto:dmarc@payflow.example.com",
   "detail": "Monitoring only (p=none, pct=100): spoofed mail still delivered",
   "questions": [
    "NET-02"
   ]
  },
  {
   "id": "E4",
   "check": "MTA-STS",
   "result": "Weak",
   "value": "none",
   "detail": "Inbound mail encryption is not enforced",
   "questions": [
    "NET-02.2"
   ]
  },
  {
   "id": "E5",
   "check": "TLS-RPT",
   "result": "Weak",
   "value": "none",
   "detail": "Mail TLS failure reporting not configured",
   "questions": [
    "NET-02.2"
   ]
  },
  {
   "id": "E6",
   "check": "DNSSEC",
   "result": "Weak",
   "value": "no DS record",
   "detail": "DNS answers are not signed",
   "questions": [
    "NET-02.3"
   ]
  },
  {
   "id": "E7",
   "check": "CAA",
   "result": "Weak",
   "value": "none",
   "detail": "Any CA may issue certificates",
   "questions": [
    "NET-02.3"
   ]
  },
  {
   "id": "W1",
   "check": "HTTPS reachable",
   "result": "Pass",
   "value": "HTTP 200",
   "detail": "",
   "questions": [
    "NET-03"
   ]
  },
  {
   "id": "W2",
   "check": "HTTP to HTTPS redirect",
   "result": "Pass",
   "value": "HTTP 301 -> https://payflow.example.com/",
   "detail": "",
   "questions": [
    "NET-03"
   ]
  },
  {
   "id": "W3",
   "check": "TLS version and certificate",
   "result": "Pass",
   "value": "TLSv1.3; issuer Example CA; expires 2027-06-01",
   "detail": "Modern TLS, valid certificate",
   "questions": [
    "NET-03.1"
   ]
  },
  {
   "id": "W4",
   "check": "HSTS",
   "result": "Pass",
   "value": "max-age=31536000",
   "detail": "At least 180 days required for Pass",
   "questions": [
    "NET-03"
   ]
  },
  {
   "id": "W5",
   "check": "Security headers",
   "result": "Weak",
   "value": "Content-Security-Policy no, X-Frame-Options or frame-ancestors yes, X-Content-Type-Options: nosniff yes, Referrer-Policy no",
   "detail": "",
   "questions": [
    "NET-03.2"
   ]
  },
  {
   "id": "W6",
   "check": "Software version shown",
   "result": "Weak",
   "value": "nginx/1.18.0",
   "detail": "Version numbers help attackers pick exploits",
   "questions": [
    "NET-03.3"
   ]
  },
  {
   "id": "W7",
   "check": "security.txt",
   "result": "Weak",
   "value": "missing",
   "detail": "No published way to report vulnerabilities",
   "questions": [
    "TVM-02"
   ]
  }
 ],
 "attribution": {
  "www_cname": [
   "payflow.hosted-cms.example.net."
  ],
  "a_records": [
   "203.0.113.70"
  ],
  "cert_subject_org": "Marketing Agency Example Ltd",
  "cert_subject_cn": "payflow.example.com",
  "note": "Compare with the vendor's legal entity; a CNAME to a hosting or marketing platform means the website may be run by a third party."
 },
 "compare": {
  "previous_checked_at": "2026-09-01T10:00:00Z",
  "worse": [
   {
    "id": "E3",
    "check": "DMARC",
    "was": "Pass",
    "now": "Weak",
    "value": "v=DMARC1; p=none; rua=mailto:dmarc@payflow.example.com"
   },
   {
    "id": "W6",
    "check": "Software version shown",
    "was": "Pass",
    "now": "Weak",
    "value": "nginx/1.18.0"
   }
  ]
 }
}
```
