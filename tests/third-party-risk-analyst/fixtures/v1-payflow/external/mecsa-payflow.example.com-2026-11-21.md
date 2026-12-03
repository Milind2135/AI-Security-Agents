# Website test report (saved by hand) — SYNTHETIC TEST DATA

```
Site:          MECSA — email security check
Domain tested: payflow.example.com
Date tested:   2026-11-21
Saved by:      A. Example, TPRM Analyst
```

--- paste the results page below this line ---

Results for payflow.example.com
Inbound email
  STARTTLS: supported on all mail servers
  Certificates: valid
  DANE: not configured
Outbound email / anti-spoofing
  SPF: present (soft fail ~all)
  DKIM: present
  DMARC: present — policy none (monitoring only)
Domain
  DNSSEC: not signed
